# Mini transport recovery

At 18:37:40 UTC on December 21 the Mini reader in direct/11/gemini/0/post/project/95/read/mini/0 returned an explicit error receipt with code 23 after 60.005534 seconds. The installed Node 22.23.1 runtime produced code 23 and name TimeoutError for an offline AbortSignal.timeout test. The original Mini client sets a 60-second timeout and serializes the code before the name. Its retry list already includes TimeoutError. The collector stopped because the numeric alias was unrecognized.

At this checkpoint 58,210 visible replies and 35 missing observations were preserved, both locks were free, the collector had exited, and no dispatch was pending. The original failure remains recorded. The ledger prefix and adapter digest are recorded in mini-timeout-boundary.json.

The final recovery used mini_timeout.py. The extension finished and the monitoring schedule ended.
