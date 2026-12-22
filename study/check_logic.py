"""Non-empirical positive and negative controls for scoring; no generation or study records."""
from audit import check_materials,verify_source
from materials import instances
from score import decode,buildsummary,group
from design import capped
from teach import visible
import numpy as np
def main():
    verify_source();check_materials()
    assert decode('1')=='1' and decode('\n2 ')=='2'
    assert not any(decode(t) for t in ['0','1.','1 or 2','my option 1',''])
    assert visible('value = 207.',207) and not visible('1207',207)
    assert capped('word '*200).split()==['word']*95
    a=[]
    for c in instances('locked_main'):
        s=c['side']
        for p in c['probes']:
            for method in ('none','full','oracle','ordinary','starter','observer','conditional'):
                if method=='none' and s:continue
                # Deliberately pick the wrong answer for observer, correct for starter,
                # and a fixed left position for ordinary, regardless of assignment.
                choice={'observer':str(3-int(p['answer'])),'ordinary':'1','none':'1'}.get(method,p['answer'])
                a.append(dict(block=c['block'],family=c['family'],axis=c['axis'],domain=c['domain'],cue=p['cue'],
                       arm=method,side=s,valid_digit=True,reader='fixture',writer='fixture',digit=choice,
                       correct=.5 if method=='none' else int(choice==p['answer'])))
    t=buildsummary(a)
    assert t['contrasts']['starter-ordinary']['delta']==.5
    assert t['fork_counts']['observer']=={'both_wrong':96}
    assert t['fork_counts']['ordinary']=={'same':96}
    assert t['fork_counts']['starter']=={'both_right':96}
    assert abs(t['contrasts']['starter-ordinary']['signflip_p']-2/(2**24))<1e-12
    print('Offline controls: fixed left 50%, reversed 0%, correct 100%, sign calculation, pairing, strict digit and numeral tests pass.')
if __name__=='__main__':main()
