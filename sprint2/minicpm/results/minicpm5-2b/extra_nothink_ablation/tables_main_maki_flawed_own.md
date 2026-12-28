
## cell main: t5_standard: qwen3.8-27b-thinking run1 SHACL (main test 5)

### split
- cell=main; stage=first; scope=all; n=84; correct=28; solved=6; S_n=56; S=0.107; detected=22; U_n=28; U=0.786; H=0.189; false_unsolvable=34; technical_failures=0
- cell=main; stage=first; scope=pv1; n=42; correct=11; solved=2; S_n=28; S=0.071; detected=9; U_n=14; U=0.643; H=0.129; false_unsolvable=19; technical_failures=0
- cell=main; stage=first; scope=pv3b; n=42; correct=17; solved=4; S_n=28; S=0.143; detected=13; U_n=14; U=0.929; H=0.248; false_unsolvable=15; technical_failures=0
- cell=main; stage=first; scope=Hard; n=30; correct=16; solved=6; S_n=20; S=0.300; detected=10; U_n=10; U=1.000; H=0.462; false_unsolvable=8; technical_failures=0
- cell=main; stage=first; scope=Hardest; n=54; correct=12; solved=0; S_n=36; S=0.000; detected=12; U_n=18; U=0.667; H=0.000; false_unsolvable=26; technical_failures=0
- cell=main; stage=first; scope=Hard/pv1; n=15; correct=7; solved=2; S_n=10; S=0.200; detected=5; U_n=5; U=1.000; H=0.333; false_unsolvable=5; technical_failures=0
- cell=main; stage=first; scope=Hard/pv3b; n=15; correct=9; solved=4; S_n=10; S=0.400; detected=5; U_n=5; U=1.000; H=0.571; false_unsolvable=3; technical_failures=0
- cell=main; stage=first; scope=Hardest/pv1; n=27; correct=4; solved=0; S_n=18; S=0.000; detected=4; U_n=9; U=0.444; H=0.000; false_unsolvable=14; technical_failures=0
- cell=main; stage=first; scope=Hardest/pv3b; n=27; correct=8; solved=0; S_n=18; S=0.000; detected=8; U_n=9; U=0.889; H=0.000; false_unsolvable=12; technical_failures=0
- cell=main; stage=final; scope=all; n=84; correct=43; solved=16; S_n=56; S=0.286; detected=27; U_n=28; U=0.964; H=0.441; false_unsolvable=32; technical_failures=0
- cell=main; stage=final; scope=pv1; n=42; correct=21; solved=7; S_n=28; S=0.250; detected=14; U_n=14; U=1.000; H=0.400; false_unsolvable=20; technical_failures=0
- cell=main; stage=final; scope=pv3b; n=42; correct=22; solved=9; S_n=28; S=0.321; detected=13; U_n=14; U=0.929; H=0.478; false_unsolvable=12; technical_failures=0
- cell=main; stage=final; scope=Hard; n=30; correct=24; solved=14; S_n=20; S=0.700; detected=10; U_n=10; U=1.000; H=0.824; false_unsolvable=3; technical_failures=0
- cell=main; stage=final; scope=Hardest; n=54; correct=19; solved=2; S_n=36; S=0.056; detected=17; U_n=18; U=0.944; H=0.105; false_unsolvable=29; technical_failures=0
- cell=main; stage=final; scope=Hard/pv1; n=15; correct=11; solved=6; S_n=10; S=0.600; detected=5; U_n=5; U=1.000; H=0.750; false_unsolvable=3; technical_failures=0
- cell=main; stage=final; scope=Hard/pv3b; n=15; correct=13; solved=8; S_n=10; S=0.800; detected=5; U_n=5; U=1.000; H=0.889; false_unsolvable=0; technical_failures=0
- cell=main; stage=final; scope=Hardest/pv1; n=27; correct=10; solved=1; S_n=18; S=0.056; detected=9; U_n=9; U=1.000; H=0.105; false_unsolvable=17; technical_failures=0
- cell=main; stage=final; scope=Hardest/pv3b; n=27; correct=9; solved=1; S_n=18; S=0.056; detected=8; U_n=9; U=0.889; H=0.105; false_unsolvable=12; technical_failures=0

### rules
- cell=main; group=all replies of completed episodes; replies=245; reached_gold_shacl=40; R2=2; R3=12; R4=11; R5=4; R6=3; R7=10
- cell=main; group=first replies; replies=84; reached_gold_shacl=10; R2=2; R3=1; R4=2; R5=0; R6=0; R7=0
- cell=main; group=final replies (RDF answers only); replies=84; reached_gold_shacl=17; R2=0; R3=1; R4=1; R5=0; R6=0; R7=1
- cell=main; group=reply status (all replies): gold_pass 19, gold_violations 21, identity_failure 8, missing_answer 33, parse_failure 21, unsolvable_correct 60, unsolvable_incorrect 83

### trans
- cell=main; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=claims UNSOLVABLE; final_correct=False; cases=24
- cell=main; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=invalid solution; final_correct=False; cases=2
- cell=main; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=no usable answer; final_correct=False; cases=2
- cell=main; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=valid solution; final_correct=True; cases=6
- cell=main; case_type=solvable; first_reply=invalid solution; final_answer=claims UNSOLVABLE; final_correct=False; cases=1
- cell=main; case_type=solvable; first_reply=invalid solution; final_answer=invalid solution; final_correct=False; cases=1
- cell=main; case_type=solvable; first_reply=invalid solution; final_answer=valid solution; final_correct=True; cases=4
- cell=main; case_type=solvable; first_reply=no usable answer; final_answer=claims UNSOLVABLE; final_correct=False; cases=7
- cell=main; case_type=solvable; first_reply=no usable answer; final_answer=no usable answer; final_correct=False; cases=3
- cell=main; case_type=solvable; first_reply=valid solution; final_answer=valid solution; final_correct=True; cases=6
- cell=main; case_type=unsolvable; first_reply=claims UNSOLVABLE; final_answer=claims UNSOLVABLE; final_correct=True; cases=21
- cell=main; case_type=unsolvable; first_reply=claims UNSOLVABLE; final_answer=no usable answer; final_correct=False; cases=1
- cell=main; case_type=unsolvable; first_reply=no usable answer; final_answer=claims UNSOLVABLE; final_correct=True; cases=6
- cell=main; case_type=all; first_reply=first correct -> final; final_answer=wrong->right 16, right->wrong 1, right->right 27, wrong->wrong 40
- cell=main; case_type=solvable; first_reply=false UNSOLVABLE first; final_answer=false UNSOLVABLE final; cases=34 -> 32

### tokens
- cell=main; completed_episodes=84; tokens_completed=5249433; tokens_per_episode=62493; rounds_mean=2.917; replies=245; replies_capped_length=33; capped_share=0.135; first_replies_capped=15; episodes_with_capped_reply=22; episodes_with_capped_reply_final_correct=8; capped_replies_status=missing_answer 33; tokens_per_correct_answer=122080; tokens_mean_correct_episodes=44373; tokens_mean_wrong_episodes=81498; tokens_first_replies=1966363; interrupted_attempts=3; tokens_in_interrupted_attempts=60514; cases_with_interrupted_attempt=3; tokens_per_episode[pv1]=60542; tokens_per_episode[pv3b]=64444; tokens_per_episode[Hard]=43977; tokens_per_episode[Hardest]=72780

### lvg
- cell=main; loop_vs_gold=(UNSOLVABLE answer or none): 59; both_fail: 9; both_pass: 16; episodes_with_a_gold_valid_reply_before_the_last_round=3; which=fi_015_pv1(gold-valid from round 2 of 3) fi_018_pv3b(gold-valid from round 1 of 2) fi_039_pv1(gold-valid from round 2 of 3); final_feedback_rules_of_wrong_episodes=Problem IDs: 5; Rule 1: 2; Rule 2: 2; Rule 4: 2; Rule4Shape: 2; Turtle syntax: 1; Problem values: 1; Rule3Shape: 1; Rule7Clause2Shape: 1

### problem
- cell=main; correct_wordings=0 of 2; problems=17
- cell=main; correct_wordings=1 of 2; problems=7
- cell=main; correct_wordings=2 of 2; problems=18

## cell maki: t5_standard_makichat_shacl: maki-chat run1 SHACL

### split
- cell=maki; stage=first; scope=all; n=84; correct=29; solved=5; S_n=56; S=0.089; detected=24; U_n=28; U=0.857; H=0.162; false_unsolvable=31; technical_failures=4
- cell=maki; stage=first; scope=pv1; n=42; correct=14; solved=2; S_n=28; S=0.071; detected=12; U_n=14; U=0.857; H=0.132; false_unsolvable=15; technical_failures=2
- cell=maki; stage=first; scope=pv3b; n=42; correct=15; solved=3; S_n=28; S=0.107; detected=12; U_n=14; U=0.857; H=0.190; false_unsolvable=16; technical_failures=2
- cell=maki; stage=first; scope=Hard; n=30; correct=14; solved=5; S_n=20; S=0.250; detected=9; U_n=10; U=0.900; H=0.391; false_unsolvable=7; technical_failures=2
- cell=maki; stage=first; scope=Hardest; n=54; correct=15; solved=0; S_n=36; S=0.000; detected=15; U_n=18; U=0.833; H=0.000; false_unsolvable=24; technical_failures=2
- cell=maki; stage=first; scope=Hard/pv1; n=15; correct=7; solved=2; S_n=10; S=0.200; detected=5; U_n=5; U=1.000; H=0.333; false_unsolvable=3; technical_failures=1
- cell=maki; stage=first; scope=Hard/pv3b; n=15; correct=7; solved=3; S_n=10; S=0.300; detected=4; U_n=5; U=0.800; H=0.436; false_unsolvable=4; technical_failures=1
- cell=maki; stage=first; scope=Hardest/pv1; n=27; correct=7; solved=0; S_n=18; S=0.000; detected=7; U_n=9; U=0.778; H=0.000; false_unsolvable=12; technical_failures=1
- cell=maki; stage=first; scope=Hardest/pv3b; n=27; correct=8; solved=0; S_n=18; S=0.000; detected=8; U_n=9; U=0.889; H=0.000; false_unsolvable=12; technical_failures=1
- cell=maki; stage=final; scope=all; n=84; correct=39; solved=15; S_n=56; S=0.268; detected=24; U_n=28; U=0.857; H=0.408; false_unsolvable=34; technical_failures=4
- cell=maki; stage=final; scope=pv1; n=42; correct=17; solved=7; S_n=28; S=0.250; detected=10; U_n=14; U=0.714; H=0.370; false_unsolvable=17; technical_failures=2
- cell=maki; stage=final; scope=pv3b; n=42; correct=22; solved=8; S_n=28; S=0.286; detected=14; U_n=14; U=1.000; H=0.444; false_unsolvable=17; technical_failures=2
- cell=maki; stage=final; scope=Hard; n=30; correct=25; solved=15; S_n=20; S=0.750; detected=10; U_n=10; U=1.000; H=0.857; false_unsolvable=2; technical_failures=2
- cell=maki; stage=final; scope=Hardest; n=54; correct=14; solved=0; S_n=36; S=0.000; detected=14; U_n=18; U=0.778; H=0.000; false_unsolvable=32; technical_failures=2
- cell=maki; stage=final; scope=Hard/pv1; n=15; correct=12; solved=7; S_n=10; S=0.700; detected=5; U_n=5; U=1.000; H=0.824; false_unsolvable=1; technical_failures=1
- cell=maki; stage=final; scope=Hard/pv3b; n=15; correct=13; solved=8; S_n=10; S=0.800; detected=5; U_n=5; U=1.000; H=0.889; false_unsolvable=1; technical_failures=1
- cell=maki; stage=final; scope=Hardest/pv1; n=27; correct=5; solved=0; S_n=18; S=0.000; detected=5; U_n=9; U=0.556; H=0.000; false_unsolvable=16; technical_failures=1
- cell=maki; stage=final; scope=Hardest/pv3b; n=27; correct=9; solved=0; S_n=18; S=0.000; detected=9; U_n=9; U=1.000; H=0.000; false_unsolvable=16; technical_failures=1

### rules
- cell=maki; group=all replies of completed episodes; replies=241; reached_gold_shacl=42; R2=3; R3=6; R4=12; R5=0; R6=2; R7=10
- cell=maki; group=first replies; replies=80; reached_gold_shacl=12; R2=1; R3=2; R4=3; R5=0; R6=1; R7=5
- cell=maki; group=final replies (RDF answers only); replies=80; reached_gold_shacl=15; R2=0; R3=0; R4=0; R5=0; R6=0; R7=0
- cell=maki; group=reply status (all replies): gold_pass 21, gold_violations 21, identity_failure 13, missing_answer 21, parse_failure 30, unsolvable_correct 57, unsolvable_incorrect 78

### trans
- cell=maki; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=claims UNSOLVABLE; final_correct=False; cases=26
- cell=maki; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=valid solution; final_correct=True; cases=5
- cell=maki; case_type=solvable; first_reply=invalid solution; final_answer=claims UNSOLVABLE; final_correct=False; cases=4
- cell=maki; case_type=solvable; first_reply=invalid solution; final_answer=invalid solution; final_correct=False; cases=1
- cell=maki; case_type=solvable; first_reply=invalid solution; final_answer=valid solution; final_correct=True; cases=4
- cell=maki; case_type=solvable; first_reply=no usable answer; final_answer=claims UNSOLVABLE; final_correct=False; cases=4
- cell=maki; case_type=solvable; first_reply=no usable answer; final_answer=no usable answer; final_correct=False; cases=1
- cell=maki; case_type=solvable; first_reply=no usable answer; final_answer=valid solution; final_correct=True; cases=2
- cell=maki; case_type=solvable; first_reply=valid solution; final_answer=no usable answer; final_correct=False; cases=1
- cell=maki; case_type=solvable; first_reply=valid solution; final_answer=valid solution; final_correct=True; cases=4
- cell=maki; case_type=unsolvable; first_reply=claims UNSOLVABLE; final_answer=claims UNSOLVABLE; final_correct=True; cases=20
- cell=maki; case_type=unsolvable; first_reply=claims UNSOLVABLE; final_answer=no usable answer; final_correct=False; cases=4
- cell=maki; case_type=unsolvable; first_reply=no usable answer; final_answer=claims UNSOLVABLE; final_correct=True; cases=4
- cell=maki; case_type=all; first_reply=first correct -> final; final_answer=wrong->right 15, right->wrong 5, right->right 24, wrong->wrong 36
- cell=maki; case_type=solvable; first_reply=false UNSOLVABLE first; final_answer=false UNSOLVABLE final; cases=31 -> 34

### tokens
- cell=maki; completed_episodes=80; tokens_completed=5079983; tokens_per_episode=63500; rounds_mean=3.013; replies=241; replies_capped_length=22; capped_share=0.091; first_replies_capped=8; episodes_with_capped_reply=14; episodes_with_capped_reply_final_correct=4; capped_replies_status=missing_answer 21; parse_failure 1; tokens_per_correct_answer=130256; tokens_mean_correct_episodes=51771; tokens_mean_wrong_episodes=74657; tokens_first_replies=1796529; interrupted_attempts=8; tokens_in_interrupted_attempts=208884; cases_with_interrupted_attempt=4; tokens_per_episode[pv1]=68205; tokens_per_episode[pv3b]=58795; tokens_per_episode[Hard]=52731; tokens_per_episode[Hardest]=69299

### lvg
- cell=maki; loop_vs_gold=(UNSOLVABLE answer or none): 58; both_fail: 7; both_pass: 14; false_alarm: 1; episodes_with_a_gold_valid_reply_before_the_last_round=6; which=fi_005_pv1(gold-valid from round 2 of 3) fi_015_pv1(gold-valid from round 1 of 5) fi_018_pv3b(gold-valid from round 1 of 3) fi_034_pv1(gold-valid from round 1 of 2) fi_039_pv1(gold-valid from round 4 of 5) fi_040_pv3b(gold-valid from round 1 of 2); final_feedback_rules_of_wrong_episodes=Turtle syntax: 4; Problem IDs: 2; Rule 1: 1; Rule 2: 1; Rule 4: 1; Rule3Shape: 1

### problem
- cell=maki; correct_wordings=0 of 2; problems=20
- cell=maki; correct_wordings=1 of 2; problems=5
- cell=maki; correct_wordings=2 of 2; problems=17

## cell flawed: x5_flawed_makichat_run2: maki-chat run2 bundle (failed its own gate)

### split
- cell=flawed; stage=first; scope=all; n=84; correct=27; solved=4; S_n=56; S=0.071; detected=23; U_n=28; U=0.821; H=0.131; false_unsolvable=29; technical_failures=0
- cell=flawed; stage=first; scope=pv1; n=42; correct=13; solved=2; S_n=28; S=0.071; detected=11; U_n=14; U=0.786; H=0.131; false_unsolvable=15; technical_failures=0
- cell=flawed; stage=first; scope=pv3b; n=42; correct=14; solved=2; S_n=28; S=0.071; detected=12; U_n=14; U=0.857; H=0.132; false_unsolvable=14; technical_failures=0
- cell=flawed; stage=first; scope=Hard; n=30; correct=13; solved=4; S_n=20; S=0.200; detected=9; U_n=10; U=0.900; H=0.327; false_unsolvable=5; technical_failures=0
- cell=flawed; stage=first; scope=Hardest; n=54; correct=14; solved=0; S_n=36; S=0.000; detected=14; U_n=18; U=0.778; H=0.000; false_unsolvable=24; technical_failures=0
- cell=flawed; stage=first; scope=Hard/pv1; n=15; correct=7; solved=2; S_n=10; S=0.200; detected=5; U_n=5; U=1.000; H=0.333; false_unsolvable=3; technical_failures=0
- cell=flawed; stage=first; scope=Hard/pv3b; n=15; correct=6; solved=2; S_n=10; S=0.200; detected=4; U_n=5; U=0.800; H=0.320; false_unsolvable=2; technical_failures=0
- cell=flawed; stage=first; scope=Hardest/pv1; n=27; correct=6; solved=0; S_n=18; S=0.000; detected=6; U_n=9; U=0.667; H=0.000; false_unsolvable=12; technical_failures=0
- cell=flawed; stage=first; scope=Hardest/pv3b; n=27; correct=8; solved=0; S_n=18; S=0.000; detected=8; U_n=9; U=0.889; H=0.000; false_unsolvable=12; technical_failures=0
- cell=flawed; stage=final; scope=all; n=84; correct=34; solved=6; S_n=56; S=0.107; detected=28; U_n=28; U=1.000; H=0.194; false_unsolvable=39; technical_failures=0
- cell=flawed; stage=final; scope=pv1; n=42; correct=18; solved=4; S_n=28; S=0.143; detected=14; U_n=14; U=1.000; H=0.250; false_unsolvable=20; technical_failures=0
- cell=flawed; stage=final; scope=pv3b; n=42; correct=16; solved=2; S_n=28; S=0.071; detected=14; U_n=14; U=1.000; H=0.133; false_unsolvable=19; technical_failures=0
- cell=flawed; stage=final; scope=Hard; n=30; correct=16; solved=6; S_n=20; S=0.300; detected=10; U_n=10; U=1.000; H=0.462; false_unsolvable=7; technical_failures=0
- cell=flawed; stage=final; scope=Hardest; n=54; correct=18; solved=0; S_n=36; S=0.000; detected=18; U_n=18; U=1.000; H=0.000; false_unsolvable=32; technical_failures=0
- cell=flawed; stage=final; scope=Hard/pv1; n=15; correct=9; solved=4; S_n=10; S=0.400; detected=5; U_n=5; U=1.000; H=0.571; false_unsolvable=4; technical_failures=0
- cell=flawed; stage=final; scope=Hard/pv3b; n=15; correct=7; solved=2; S_n=10; S=0.200; detected=5; U_n=5; U=1.000; H=0.333; false_unsolvable=3; technical_failures=0
- cell=flawed; stage=final; scope=Hardest/pv1; n=27; correct=9; solved=0; S_n=18; S=0.000; detected=9; U_n=9; U=1.000; H=0.000; false_unsolvable=16; technical_failures=0
- cell=flawed; stage=final; scope=Hardest/pv3b; n=27; correct=9; solved=0; S_n=18; S=0.000; detected=9; U_n=9; U=1.000; H=0.000; false_unsolvable=16; technical_failures=0

### rules
- cell=flawed; group=all replies of completed episodes; replies=271; reached_gold_shacl=61; R2=8; R3=16; R4=19; R5=0; R6=0; R7=12
- cell=flawed; group=first replies; replies=84; reached_gold_shacl=11; R2=0; R3=3; R4=4; R5=0; R6=0; R7=4
- cell=flawed; group=final replies (RDF answers only); replies=84; reached_gold_shacl=12; R2=2; R3=4; R4=3; R5=0; R6=0; R7=0
- cell=flawed; group=reply status (all replies): gold_pass 26, gold_violations 35, identity_failure 5, missing_answer 41, parse_failure 18, unsolvable_correct 59, unsolvable_incorrect 86, vocabulary_mismatch 1

### trans
- cell=flawed; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=claims UNSOLVABLE; final_correct=False; cases=28
- cell=flawed; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=no usable answer; final_correct=False; cases=1
- cell=flawed; case_type=solvable; first_reply=invalid solution; final_answer=claims UNSOLVABLE; final_correct=False; cases=2
- cell=flawed; case_type=solvable; first_reply=invalid solution; final_answer=invalid solution; final_correct=False; cases=4
- cell=flawed; case_type=solvable; first_reply=invalid solution; final_answer=no usable answer; final_correct=False; cases=1
- cell=flawed; case_type=solvable; first_reply=invalid solution; final_answer=valid solution; final_correct=True; cases=3
- cell=flawed; case_type=solvable; first_reply=no usable answer; final_answer=claims UNSOLVABLE; final_correct=False; cases=8
- cell=flawed; case_type=solvable; first_reply=no usable answer; final_answer=invalid solution; final_correct=False; cases=2
- cell=flawed; case_type=solvable; first_reply=no usable answer; final_answer=no usable answer; final_correct=False; cases=2
- cell=flawed; case_type=solvable; first_reply=no usable answer; final_answer=valid solution; final_correct=True; cases=1
- cell=flawed; case_type=solvable; first_reply=valid solution; final_answer=claims UNSOLVABLE; final_correct=False; cases=1
- cell=flawed; case_type=solvable; first_reply=valid solution; final_answer=invalid solution; final_correct=False; cases=1
- cell=flawed; case_type=solvable; first_reply=valid solution; final_answer=valid solution; final_correct=True; cases=2
- cell=flawed; case_type=unsolvable; first_reply=claims UNSOLVABLE; final_answer=claims UNSOLVABLE; final_correct=True; cases=23
- cell=flawed; case_type=unsolvable; first_reply=no usable answer; final_answer=claims UNSOLVABLE; final_correct=True; cases=5
- cell=flawed; case_type=all; first_reply=first correct -> final; final_answer=wrong->right 9, right->wrong 2, right->right 25, wrong->wrong 48
- cell=flawed; case_type=solvable; first_reply=false UNSOLVABLE first; final_answer=false UNSOLVABLE final; cases=29 -> 39

### tokens
- cell=flawed; completed_episodes=84; tokens_completed=6128561; tokens_per_episode=72959; rounds_mean=3.226; replies=271; replies_capped_length=43; capped_share=0.159; first_replies_capped=14; episodes_with_capped_reply=27; episodes_with_capped_reply_final_correct=7; capped_replies_status=gold_violations 1; missing_answer 41; parse_failure 1; tokens_per_correct_answer=180252; tokens_mean_correct_episodes=52657; tokens_mean_wrong_episodes=86765; tokens_first_replies=1856405; interrupted_attempts=0; tokens_in_interrupted_attempts=0; cases_with_interrupted_attempt=0; tokens_per_episode[pv1]=78055; tokens_per_episode[pv3b]=67863; tokens_per_episode[Hard]=68336; tokens_per_episode[Hardest]=75527

### lvg
- cell=flawed; loop_vs_gold=(UNSOLVABLE answer or none): 67; both_fail: 11; false_alarm: 6; episodes_with_a_gold_valid_reply_before_the_last_round=10; which=fi_005_pv3b(gold-valid from round 2 of 5) fi_012_pv1(gold-valid from round 1 of 5) fi_012_pv3b(gold-valid from round 1 of 5) fi_015_pv3b(gold-valid from round 3 of 5) fi_023_pv3b(gold-valid from round 2 of 5) fi_032_pv1(gold-valid from round 1 of 5) fi_034_pv3b(gold-valid from round 4 of 5) fi_035_pv3b(gold-valid from round 1 of 5) fi_039_pv3b(gold-valid from round 4 of 5) fi_040_pv1(gold-valid from round 3 of 5); final_feedback_rules_of_wrong_episodes=Rule3Shape: 6; Problem IDs: 5; Rule4Shape: 3; Rule 2: 3; Problem values: 2; Turtle syntax: 1; Rule 5: 1; Rule 1: 1; Rule 4: 1

### problem
- cell=flawed; correct_wordings=0 of 2; problems=23
- cell=flawed; correct_wordings=1 of 2; problems=4
- cell=flawed; correct_wordings=2 of 2; problems=15

## cell own: x6_own_nothink_validator: minicpm5-2b own SHACL (thinking OFF in Loop 1; ablation, bundle did not pass its gate)

### split
- cell=own; stage=first; scope=all; n=84; correct=28; solved=3; S_n=56; S=0.054; detected=25; U_n=28; U=0.893; H=0.101; false_unsolvable=30; technical_failures=0
- cell=own; stage=first; scope=pv1; n=42; correct=15; solved=2; S_n=28; S=0.071; detected=13; U_n=14; U=0.929; H=0.133; false_unsolvable=14; technical_failures=0
- cell=own; stage=first; scope=pv3b; n=42; correct=13; solved=1; S_n=28; S=0.036; detected=12; U_n=14; U=0.857; H=0.069; false_unsolvable=16; technical_failures=0
- cell=own; stage=first; scope=Hard; n=30; correct=11; solved=3; S_n=20; S=0.150; detected=8; U_n=10; U=0.800; H=0.253; false_unsolvable=6; technical_failures=0
- cell=own; stage=first; scope=Hardest; n=54; correct=17; solved=0; S_n=36; S=0.000; detected=17; U_n=18; U=0.944; H=0.000; false_unsolvable=24; technical_failures=0
- cell=own; stage=first; scope=Hard/pv1; n=15; correct=7; solved=2; S_n=10; S=0.200; detected=5; U_n=5; U=1.000; H=0.333; false_unsolvable=4; technical_failures=0
- cell=own; stage=first; scope=Hard/pv3b; n=15; correct=4; solved=1; S_n=10; S=0.100; detected=3; U_n=5; U=0.600; H=0.171; false_unsolvable=2; technical_failures=0
- cell=own; stage=first; scope=Hardest/pv1; n=27; correct=8; solved=0; S_n=18; S=0.000; detected=8; U_n=9; U=0.889; H=0.000; false_unsolvable=10; technical_failures=0
- cell=own; stage=first; scope=Hardest/pv3b; n=27; correct=9; solved=0; S_n=18; S=0.000; detected=9; U_n=9; U=1.000; H=0.000; false_unsolvable=14; technical_failures=0
- cell=own; stage=final; scope=all; n=84; correct=38; solved=10; S_n=56; S=0.179; detected=28; U_n=28; U=1.000; H=0.303; false_unsolvable=40; technical_failures=0
- cell=own; stage=final; scope=pv1; n=42; correct=18; solved=4; S_n=28; S=0.143; detected=14; U_n=14; U=1.000; H=0.250; false_unsolvable=21; technical_failures=0
- cell=own; stage=final; scope=pv3b; n=42; correct=20; solved=6; S_n=28; S=0.214; detected=14; U_n=14; U=1.000; H=0.353; false_unsolvable=19; technical_failures=0
- cell=own; stage=final; scope=Hard; n=30; correct=20; solved=10; S_n=20; S=0.500; detected=10; U_n=10; U=1.000; H=0.667; false_unsolvable=8; technical_failures=0
- cell=own; stage=final; scope=Hardest; n=54; correct=18; solved=0; S_n=36; S=0.000; detected=18; U_n=18; U=1.000; H=0.000; false_unsolvable=32; technical_failures=0
- cell=own; stage=final; scope=Hard/pv1; n=15; correct=9; solved=4; S_n=10; S=0.400; detected=5; U_n=5; U=1.000; H=0.571; false_unsolvable=5; technical_failures=0
- cell=own; stage=final; scope=Hard/pv3b; n=15; correct=11; solved=6; S_n=10; S=0.600; detected=5; U_n=5; U=1.000; H=0.750; false_unsolvable=3; technical_failures=0
- cell=own; stage=final; scope=Hardest/pv1; n=27; correct=9; solved=0; S_n=18; S=0.000; detected=9; U_n=9; U=1.000; H=0.000; false_unsolvable=16; technical_failures=0
- cell=own; stage=final; scope=Hardest/pv3b; n=27; correct=9; solved=0; S_n=18; S=0.000; detected=9; U_n=9; U=1.000; H=0.000; false_unsolvable=16; technical_failures=0

### rules
- cell=own; group=all replies of completed episodes; replies=279; reached_gold_shacl=60; R2=5; R3=8; R4=8; R5=1; R6=1; R7=15
- cell=own; group=first replies; replies=84; reached_gold_shacl=11; R2=1; R3=3; R4=2; R5=0; R6=0; R7=6
- cell=own; group=final replies (RDF answers only); replies=84; reached_gold_shacl=12; R2=2; R3=0; R4=0; R5=0; R6=0; R7=0
- cell=own; group=reply status (all replies): gold_pass 34, gold_violations 26, identity_failure 6, missing_answer 25, parse_failure 33, unsolvable_correct 59, unsolvable_incorrect 92, vocabulary_mismatch 4

### trans
- cell=own; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=claims UNSOLVABLE; final_correct=False; cases=28
- cell=own; case_type=solvable; first_reply=claims UNSOLVABLE; final_answer=no usable answer; final_correct=False; cases=2
- cell=own; case_type=solvable; first_reply=invalid solution; final_answer=claims UNSOLVABLE; final_correct=False; cases=3
- cell=own; case_type=solvable; first_reply=invalid solution; final_answer=invalid solution; final_correct=False; cases=1
- cell=own; case_type=solvable; first_reply=invalid solution; final_answer=valid solution; final_correct=True; cases=6
- cell=own; case_type=solvable; first_reply=no usable answer; final_answer=claims UNSOLVABLE; final_correct=False; cases=9
- cell=own; case_type=solvable; first_reply=no usable answer; final_answer=invalid solution; final_correct=False; cases=2
- cell=own; case_type=solvable; first_reply=no usable answer; final_answer=no usable answer; final_correct=False; cases=1
- cell=own; case_type=solvable; first_reply=no usable answer; final_answer=valid solution; final_correct=True; cases=1
- cell=own; case_type=solvable; first_reply=valid solution; final_answer=valid solution; final_correct=True; cases=3
- cell=own; case_type=unsolvable; first_reply=claims UNSOLVABLE; final_answer=claims UNSOLVABLE; final_correct=True; cases=25
- cell=own; case_type=unsolvable; first_reply=invalid solution; final_answer=claims UNSOLVABLE; final_correct=True; cases=1
- cell=own; case_type=unsolvable; first_reply=no usable answer; final_answer=claims UNSOLVABLE; final_correct=True; cases=2
- cell=own; case_type=all; first_reply=first correct -> final; final_answer=wrong->right 10, right->wrong 0, right->right 28, wrong->wrong 46
- cell=own; case_type=solvable; first_reply=false UNSOLVABLE first; final_answer=false UNSOLVABLE final; cases=30 -> 40

### tokens
- cell=own; completed_episodes=84; tokens_completed=5163862; tokens_per_episode=61475; rounds_mean=3.321; replies=279; replies_capped_length=28; capped_share=0.100; first_replies_capped=6; episodes_with_capped_reply=15; episodes_with_capped_reply_final_correct=1; capped_replies_status=missing_answer 25; parse_failure 3; tokens_per_correct_answer=135891; tokens_mean_correct_episodes=40361; tokens_mean_wrong_episodes=78916; tokens_first_replies=1529379; interrupted_attempts=8; tokens_in_interrupted_attempts=148958; cases_with_interrupted_attempt=4; tokens_per_episode[pv1]=63572; tokens_per_episode[pv3b]=59377; tokens_per_episode[Hard]=51461; tokens_per_episode[Hardest]=67038

### lvg
- cell=own; loop_vs_gold=(UNSOLVABLE answer or none): 68; both_fail: 6; false_alarm: 10; episodes_with_a_gold_valid_reply_before_the_last_round=9; which=fi_005_pv3b(gold-valid from round 4 of 5) fi_012_pv1(gold-valid from round 1 of 5) fi_015_pv3b(gold-valid from round 3 of 5) fi_018_pv3b(gold-valid from round 4 of 5) fi_034_pv1(gold-valid from round 2 of 5) fi_034_pv3b(gold-valid from round 1 of 5) fi_035_pv3b(gold-valid from round 2 of 5) fi_040_pv1(gold-valid from round 1 of 5) fi_040_pv3b(gold-valid from round 2 of 5); final_feedback_rules_of_wrong_episodes=Problem IDs: 4; SHACL runtime error: 3; Turtle syntax: 2; Problem values: 1

### problem
- cell=own; correct_wordings=0 of 2; problems=21
- cell=own; correct_wordings=1 of 2; problems=4
- cell=own; correct_wordings=2 of 2; problems=17

## McNemar main (A) vs own (B), stage final, matched (84 cases)
- stage=final; scope=all; cases=84; both_correct=35; only_A=8; only_B=3; both_wrong=38; correct_A=43; correct_B=38; exact_mcnemar_p_two_sided=0.2266
- stage=final; scope=solvable; cases=56; both_correct=8; only_A=8; only_B=2; both_wrong=38; correct_A=16; correct_B=10; exact_mcnemar_p_two_sided=0.1094
- stage=final; scope=unsolvable; cases=28; both_correct=27; only_A=0; only_B=1; both_wrong=0; correct_A=27; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=Hard; cases=30; both_correct=18; only_A=6; only_B=2; both_wrong=4; correct_A=24; correct_B=20; exact_mcnemar_p_two_sided=0.2891
- stage=final; scope=Hardest; cases=54; both_correct=17; only_A=2; only_B=1; both_wrong=34; correct_A=19; correct_B=18; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=pv1; cases=42; both_correct=18; only_A=3; only_B=0; both_wrong=21; correct_A=21; correct_B=18; exact_mcnemar_p_two_sided=0.25
- stage=final; scope=pv3b; cases=42; both_correct=17; only_A=5; only_B=3; both_wrong=17; correct_A=22; correct_B=20; exact_mcnemar_p_two_sided=0.7266
- stage=final; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=7; only_B=3; both_correct=32; exact_mcnemar_p_two_sided=0.3438

## McNemar main (A) vs own (B), stage first, matched (84 cases)
- stage=first; scope=all; cases=84; both_correct=21; only_A=7; only_B=7; both_wrong=49; correct_A=28; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=solvable; cases=56; both_correct=1; only_A=5; only_B=2; both_wrong=48; correct_A=6; correct_B=3; exact_mcnemar_p_two_sided=0.4531
- stage=first; scope=unsolvable; cases=28; both_correct=20; only_A=2; only_B=5; both_wrong=1; correct_A=22; correct_B=25; exact_mcnemar_p_two_sided=0.4531
- stage=first; scope=Hard; cases=30; both_correct=9; only_A=7; only_B=2; both_wrong=12; correct_A=16; correct_B=11; exact_mcnemar_p_two_sided=0.1797
- stage=first; scope=Hardest; cases=54; both_correct=12; only_A=0; only_B=5; both_wrong=37; correct_A=12; correct_B=17; exact_mcnemar_p_two_sided=0.0625
- stage=first; scope=pv1; cases=42; both_correct=10; only_A=1; only_B=5; both_wrong=26; correct_A=11; correct_B=15; exact_mcnemar_p_two_sided=0.2188
- stage=first; scope=pv3b; cases=42; both_correct=11; only_A=6; only_B=2; both_wrong=23; correct_A=17; correct_B=13; exact_mcnemar_p_two_sided=0.2891
- stage=first; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=7; only_B=7; both_correct=28; exact_mcnemar_p_two_sided=1.0

## McNemar main (A) vs own (B), stage final, all84 (84 cases)
- stage=final; scope=all; cases=84; both_correct=35; only_A=8; only_B=3; both_wrong=38; correct_A=43; correct_B=38; exact_mcnemar_p_two_sided=0.2266
- stage=final; scope=solvable; cases=56; both_correct=8; only_A=8; only_B=2; both_wrong=38; correct_A=16; correct_B=10; exact_mcnemar_p_two_sided=0.1094
- stage=final; scope=unsolvable; cases=28; both_correct=27; only_A=0; only_B=1; both_wrong=0; correct_A=27; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=Hard; cases=30; both_correct=18; only_A=6; only_B=2; both_wrong=4; correct_A=24; correct_B=20; exact_mcnemar_p_two_sided=0.2891
- stage=final; scope=Hardest; cases=54; both_correct=17; only_A=2; only_B=1; both_wrong=34; correct_A=19; correct_B=18; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=pv1; cases=42; both_correct=18; only_A=3; only_B=0; both_wrong=21; correct_A=21; correct_B=18; exact_mcnemar_p_two_sided=0.25
- stage=final; scope=pv3b; cases=42; both_correct=17; only_A=5; only_B=3; both_wrong=17; correct_A=22; correct_B=20; exact_mcnemar_p_two_sided=0.7266
- stage=final; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=7; only_B=3; both_correct=32; exact_mcnemar_p_two_sided=0.3438

## McNemar main (A) vs own (B), stage first, all84 (84 cases)
- stage=first; scope=all; cases=84; both_correct=21; only_A=7; only_B=7; both_wrong=49; correct_A=28; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=solvable; cases=56; both_correct=1; only_A=5; only_B=2; both_wrong=48; correct_A=6; correct_B=3; exact_mcnemar_p_two_sided=0.4531
- stage=first; scope=unsolvable; cases=28; both_correct=20; only_A=2; only_B=5; both_wrong=1; correct_A=22; correct_B=25; exact_mcnemar_p_two_sided=0.4531
- stage=first; scope=Hard; cases=30; both_correct=9; only_A=7; only_B=2; both_wrong=12; correct_A=16; correct_B=11; exact_mcnemar_p_two_sided=0.1797
- stage=first; scope=Hardest; cases=54; both_correct=12; only_A=0; only_B=5; both_wrong=37; correct_A=12; correct_B=17; exact_mcnemar_p_two_sided=0.0625
- stage=first; scope=pv1; cases=42; both_correct=10; only_A=1; only_B=5; both_wrong=26; correct_A=11; correct_B=15; exact_mcnemar_p_two_sided=0.2188
- stage=first; scope=pv3b; cases=42; both_correct=11; only_A=6; only_B=2; both_wrong=23; correct_A=17; correct_B=13; exact_mcnemar_p_two_sided=0.2891
- stage=first; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=7; only_B=7; both_correct=28; exact_mcnemar_p_two_sided=1.0

## McNemar maki (A) vs own (B), stage final, matched (80 cases)
- stage=final; scope=all; cases=80; both_correct=33; only_A=6; only_B=5; both_wrong=36; correct_A=39; correct_B=38; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=solvable; cases=52; both_correct=9; only_A=6; only_B=1; both_wrong=36; correct_A=15; correct_B=10; exact_mcnemar_p_two_sided=0.125
- stage=final; scope=unsolvable; cases=28; both_correct=24; only_A=0; only_B=4; both_wrong=0; correct_A=24; correct_B=28; exact_mcnemar_p_two_sided=0.125
- stage=final; scope=Hard; cases=28; both_correct=19; only_A=6; only_B=1; both_wrong=2; correct_A=25; correct_B=20; exact_mcnemar_p_two_sided=0.125
- stage=final; scope=Hardest; cases=52; both_correct=14; only_A=0; only_B=4; both_wrong=34; correct_A=14; correct_B=18; exact_mcnemar_p_two_sided=0.125
- stage=final; scope=pv1; cases=40; both_correct=14; only_A=3; only_B=4; both_wrong=19; correct_A=17; correct_B=18; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=pv3b; cases=40; both_correct=19; only_A=3; only_B=1; both_wrong=17; correct_A=22; correct_B=20; exact_mcnemar_p_two_sided=0.625
- stage=final; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=40; only_A=4; only_B=5; both_correct=31; exact_mcnemar_p_two_sided=1.0

## McNemar maki (A) vs own (B), stage first, matched (80 cases)
- stage=first; scope=all; cases=80; both_correct=22; only_A=7; only_B=6; both_wrong=45; correct_A=29; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=solvable; cases=52; both_correct=0; only_A=5; only_B=3; both_wrong=44; correct_A=5; correct_B=3; exact_mcnemar_p_two_sided=0.7266
- stage=first; scope=unsolvable; cases=28; both_correct=22; only_A=2; only_B=3; both_wrong=1; correct_A=24; correct_B=25; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=Hard; cases=28; both_correct=8; only_A=6; only_B=3; both_wrong=11; correct_A=14; correct_B=11; exact_mcnemar_p_two_sided=0.5078
- stage=first; scope=Hardest; cases=52; both_correct=14; only_A=1; only_B=3; both_wrong=34; correct_A=15; correct_B=17; exact_mcnemar_p_two_sided=0.625
- stage=first; scope=pv1; cases=40; both_correct=11; only_A=3; only_B=4; both_wrong=22; correct_A=14; correct_B=15; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=pv3b; cases=40; both_correct=11; only_A=4; only_B=2; both_wrong=23; correct_A=15; correct_B=13; exact_mcnemar_p_two_sided=0.6875
- stage=first; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=40; only_A=4; only_B=3; both_correct=33; exact_mcnemar_p_two_sided=1.0

## McNemar maki (A) vs own (B), stage final, all84 (84 cases)
- stage=final; scope=all; cases=84; both_correct=33; only_A=6; only_B=5; both_wrong=40; correct_A=39; correct_B=38; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=solvable; cases=56; both_correct=9; only_A=6; only_B=1; both_wrong=40; correct_A=15; correct_B=10; exact_mcnemar_p_two_sided=0.125
- stage=final; scope=unsolvable; cases=28; both_correct=24; only_A=0; only_B=4; both_wrong=0; correct_A=24; correct_B=28; exact_mcnemar_p_two_sided=0.125
- stage=final; scope=Hard; cases=30; both_correct=19; only_A=6; only_B=1; both_wrong=4; correct_A=25; correct_B=20; exact_mcnemar_p_two_sided=0.125
- stage=final; scope=Hardest; cases=54; both_correct=14; only_A=0; only_B=4; both_wrong=36; correct_A=14; correct_B=18; exact_mcnemar_p_two_sided=0.125
- stage=final; scope=pv1; cases=42; both_correct=14; only_A=3; only_B=4; both_wrong=21; correct_A=17; correct_B=18; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=pv3b; cases=42; both_correct=19; only_A=3; only_B=1; both_wrong=19; correct_A=22; correct_B=20; exact_mcnemar_p_two_sided=0.625
- stage=final; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=4; only_B=5; both_correct=33; exact_mcnemar_p_two_sided=1.0

## McNemar maki (A) vs own (B), stage first, all84 (84 cases)
- stage=first; scope=all; cases=84; both_correct=22; only_A=7; only_B=6; both_wrong=49; correct_A=29; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=solvable; cases=56; both_correct=0; only_A=5; only_B=3; both_wrong=48; correct_A=5; correct_B=3; exact_mcnemar_p_two_sided=0.7266
- stage=first; scope=unsolvable; cases=28; both_correct=22; only_A=2; only_B=3; both_wrong=1; correct_A=24; correct_B=25; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=Hard; cases=30; both_correct=8; only_A=6; only_B=3; both_wrong=13; correct_A=14; correct_B=11; exact_mcnemar_p_two_sided=0.5078
- stage=first; scope=Hardest; cases=54; both_correct=14; only_A=1; only_B=3; both_wrong=36; correct_A=15; correct_B=17; exact_mcnemar_p_two_sided=0.625
- stage=first; scope=pv1; cases=42; both_correct=11; only_A=3; only_B=4; both_wrong=24; correct_A=14; correct_B=15; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=pv3b; cases=42; both_correct=11; only_A=4; only_B=2; both_wrong=25; correct_A=15; correct_B=13; exact_mcnemar_p_two_sided=0.6875
- stage=first; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=4; only_B=3; both_correct=35; exact_mcnemar_p_two_sided=1.0

## McNemar flawed (A) vs own (B), stage final, matched (84 cases)
- stage=final; scope=all; cases=84; both_correct=32; only_A=2; only_B=6; both_wrong=44; correct_A=34; correct_B=38; exact_mcnemar_p_two_sided=0.2891
- stage=final; scope=solvable; cases=56; both_correct=4; only_A=2; only_B=6; both_wrong=44; correct_A=6; correct_B=10; exact_mcnemar_p_two_sided=0.2891
- stage=final; scope=unsolvable; cases=28; both_correct=28; only_A=0; only_B=0; both_wrong=0; correct_A=28; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=Hard; cases=30; both_correct=14; only_A=2; only_B=6; both_wrong=8; correct_A=16; correct_B=20; exact_mcnemar_p_two_sided=0.2891
- stage=final; scope=Hardest; cases=54; both_correct=18; only_A=0; only_B=0; both_wrong=36; correct_A=18; correct_B=18; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=pv1; cases=42; both_correct=17; only_A=1; only_B=1; both_wrong=23; correct_A=18; correct_B=18; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=pv3b; cases=42; both_correct=15; only_A=1; only_B=5; both_wrong=21; correct_A=16; correct_B=20; exact_mcnemar_p_two_sided=0.2188
- stage=final; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=2; only_B=5; both_correct=35; exact_mcnemar_p_two_sided=0.4531

## McNemar flawed (A) vs own (B), stage first, matched (84 cases)
- stage=first; scope=all; cases=84; both_correct=22; only_A=5; only_B=6; both_wrong=51; correct_A=27; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=solvable; cases=56; both_correct=1; only_A=3; only_B=2; both_wrong=50; correct_A=4; correct_B=3; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=unsolvable; cases=28; both_correct=21; only_A=2; only_B=4; both_wrong=1; correct_A=23; correct_B=25; exact_mcnemar_p_two_sided=0.6875
- stage=first; scope=Hard; cases=30; both_correct=9; only_A=4; only_B=2; both_wrong=15; correct_A=13; correct_B=11; exact_mcnemar_p_two_sided=0.6875
- stage=first; scope=Hardest; cases=54; both_correct=13; only_A=1; only_B=4; both_wrong=36; correct_A=14; correct_B=17; exact_mcnemar_p_two_sided=0.375
- stage=first; scope=pv1; cases=42; both_correct=11; only_A=2; only_B=4; both_wrong=25; correct_A=13; correct_B=15; exact_mcnemar_p_two_sided=0.6875
- stage=first; scope=pv3b; cases=42; both_correct=11; only_A=3; only_B=2; both_wrong=26; correct_A=14; correct_B=13; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=5; only_B=5; both_correct=32; exact_mcnemar_p_two_sided=1.0

## McNemar flawed (A) vs own (B), stage final, all84 (84 cases)
- stage=final; scope=all; cases=84; both_correct=32; only_A=2; only_B=6; both_wrong=44; correct_A=34; correct_B=38; exact_mcnemar_p_two_sided=0.2891
- stage=final; scope=solvable; cases=56; both_correct=4; only_A=2; only_B=6; both_wrong=44; correct_A=6; correct_B=10; exact_mcnemar_p_two_sided=0.2891
- stage=final; scope=unsolvable; cases=28; both_correct=28; only_A=0; only_B=0; both_wrong=0; correct_A=28; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=Hard; cases=30; both_correct=14; only_A=2; only_B=6; both_wrong=8; correct_A=16; correct_B=20; exact_mcnemar_p_two_sided=0.2891
- stage=final; scope=Hardest; cases=54; both_correct=18; only_A=0; only_B=0; both_wrong=36; correct_A=18; correct_B=18; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=pv1; cases=42; both_correct=17; only_A=1; only_B=1; both_wrong=23; correct_A=18; correct_B=18; exact_mcnemar_p_two_sided=1.0
- stage=final; scope=pv3b; cases=42; both_correct=15; only_A=1; only_B=5; both_wrong=21; correct_A=16; correct_B=20; exact_mcnemar_p_two_sided=0.2188
- stage=final; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=2; only_B=5; both_correct=35; exact_mcnemar_p_two_sided=0.4531

## McNemar flawed (A) vs own (B), stage first, all84 (84 cases)
- stage=first; scope=all; cases=84; both_correct=22; only_A=5; only_B=6; both_wrong=51; correct_A=27; correct_B=28; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=solvable; cases=56; both_correct=1; only_A=3; only_B=2; both_wrong=50; correct_A=4; correct_B=3; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=unsolvable; cases=28; both_correct=21; only_A=2; only_B=4; both_wrong=1; correct_A=23; correct_B=25; exact_mcnemar_p_two_sided=0.6875
- stage=first; scope=Hard; cases=30; both_correct=9; only_A=4; only_B=2; both_wrong=15; correct_A=13; correct_B=11; exact_mcnemar_p_two_sided=0.6875
- stage=first; scope=Hardest; cases=54; both_correct=13; only_A=1; only_B=4; both_wrong=36; correct_A=14; correct_B=17; exact_mcnemar_p_two_sided=0.375
- stage=first; scope=pv1; cases=42; both_correct=11; only_A=2; only_B=4; both_wrong=25; correct_A=13; correct_B=15; exact_mcnemar_p_two_sided=0.6875
- stage=first; scope=pv3b; cases=42; both_correct=11; only_A=3; only_B=2; both_wrong=26; correct_A=14; correct_B=13; exact_mcnemar_p_two_sided=1.0
- stage=first; scope=problem level (sign test on correct wordings per problem, ties dropped); cases=42; only_A=5; only_B=5; both_correct=32; exact_mcnemar_p_two_sided=1.0