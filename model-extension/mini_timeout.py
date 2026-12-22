"""Use the reviewed buffer runner with one transport error alias for Mini."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import sys
import os
from datetime import datetime
import run_buffer as base


class MiniTimeout(base.Collector):
    def __init__(self, *args, **kwargs):
        self.mini_sent = {}
        super().__init__(*args, **kwargs)

    def apply(self, row):
        key = row['key']
        if 'job' in row:
            if row['job']['model'] == 'mini':
                self.mini_sent[key] = datetime.fromisoformat(row['utc'])
        else:
            sent = self.mini_sent.pop(key, None)
            # Node's AbortSignal.timeout(60000) raises DOMException TimeoutError
            # with numeric code 23. The original client serializes code before name.
            if sent is not None and row['out'] == {'error': '23'}:
                seconds = (datetime.fromisoformat(row['utc']) - sent).total_seconds()
                if 60 <= seconds < 65 and self.pending[key]['model'] == 'mini':
                    
                    row = dict(row, out={'error': 'TimeoutError'})
        return super().apply(row)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    os.umask(0o077)
    base.Collector = MiniTimeout
    if sys.argv[1:] == ['--check']:
        base.check()
    else:
        base.chain.check_money = base.authorize
        base.chain.statusline = base.statusline
        base.resolved.Reviewed = MiniTimeout
        base.resolved.run()
