# Comparison with published methods

The complete comparison tables of the thesis (Chapter 6). The thesis keeps a shorter version of the PDMS and navhard
tables, and this page lists every method. All values are in percent, higher is better (↑), and the best value of each column is in bold,
without the reference rows. The rows of this work are the final model as the mean of four full runs and the best run
of the final recipe.

Sources. The values are taken from the result tables of DrivoR, TOAD, RAP, DriveZero, FPD-Drive, ActWorld-JEPA,
DriveTTO, MomWorld, GraphWorld, MomADv2, AUGUstus, ZTRS, DriveSuprim and SimScale, and from the public navhard
leaderboard. Where two papers give different sub-scores for the same method, the values of the more recent paper are
used. Methods that select their output with the ground-truth scores of several predictions (best-of-N) are left out.
ActWorld-JEPA and DriveTTO selected their final configuration on the test scenes.

## navtest, PDMS (NAVSIM v1)

The PDMS of this work is computed from the same simulation as the EPDMS, with the comfort term of NAVSIM v1. With this
computation, the logged human trajectory scores 94.7, against 94.8 in the NAVSIM paper.

The methods are grouped by their approach. The last group contains methods that use additional data or computation at
test time, namely additional real or synthetic scenes, experience from reinforcement learning in a simulator, or training
and search at test time (Centaur adapts its weights to each scene, TOAD and DriveTTO search around the first plan). Several planners of the other groups also pretrain on other driving datasets, for
example AutoVLA, Qwen-Drive-1.0, DriveVLA-W0, Epona and Drive-JEPA. They stay in their group, since this data is part
of their approach. ChainFlow-VLA reports one model trained on navtrain and one trained on the larger trainval split, and
the second is listed in the last group. DrivingGPT is left out, since its PDMS is reported on navmini.

| Method | NC ↑ | DAC ↑ | TTC ↑ | Comf. ↑ | EP ↑ | PDMS ↑ |
|---|---|---|---|---|---|---|
| **Reference** | | | | | | |
| Human driver | 100 | 100 | 100 | 99.9 | 87.5 | 94.8 |
| PDM-Closed, privileged | 94.6 | 99.8 | 86.9 | 99.9 | 89.9 | 89.1 |
| **Perception and imitation** | | | | | | |
| UniAD | 97.8 | 91.9 | 92.9 | **100** | 78.8 | 83.4 |
| TransFuser | 97.7 | 92.8 | 92.8 | **100** | 79.2 | 84.0 |
| PARA-Drive | 97.9 | 92.4 | 93.0 | 99.8 | 79.3 | 84.0 |
| DRAMA | 98.0 | 93.1 | 94.8 | **100** | 80.1 | 85.5 |
| VADv2 | 98.1 | 94.8 | 94.3 | **100** | 80.6 | 86.2 |
| DiffusionDrive | 98.2 | 96.2 | 94.7 | **100** | 82.2 | 88.1 |
| DIVER | 98.5 | 96.5 | 94.9 | **100** | 82.6 | 88.3 |
| MomADv2 | 98.7 | 96.8 | 95.4 | **100** | 84.5 | 89.9 |
| GoalFlow | 98.4 | 98.3 | 94.6 | **100** | 85.0 | 90.3 |
| **Scoring and selection** | | | | | | |
| ZTRS | 98.8 | 99.5 | 95.1 | **100** | 74.7 | 86.9 |
| GTRS-Aug | 99.0 | 98.9 | 95.9 | **100** | 82.8 | 90.4 |
| Hydra-MDP++ | 98.6 | 98.6 | 95.1 | **100** | 85.7 | 91.0 |
| iPad | 98.6 | 98.3 | 94.9 | **100** | 88.0 | 91.7 |
| SparseDriveV2 | 98.5 | 98.4 | 95.0 | 99.9 | 88.6 | 92.0 |
| DrivoR | 98.9 | 98.3 | 96.2 | **100** | 89.1 | 93.1 |
| DriveSuprim | 98.6 | 98.6 | 95.5 | **100** | 91.3 | 93.5 |
| CLOVER | 99.1 | 99.0 | 96.9 | **100** | 91.7 | 94.5 |
| **World models** | | | | | | |
| Epona | 97.9 | 95.1 | 93.8 | 99.9 | 80.4 | 86.2 |
| DriveLaW | 99.0 | 97.1 | 96.7 | **100** | 81.3 | 89.1 |
| GraphWorld | 99.0 | 97.1 | 95.5 | **100** | 83.2 | 90.1 |
| MomWorld | 98.6 | 98.2 | 93.9 | **100** | 85.7 | 90.2 |
| SUV | 99.1 | 97.8 | 96.7 | **100** | 84.6 | 90.8 |
| Auto-JEPA | 98.4 | 98.3 | 95.0 | **100** | 87.1 | 91.3 |
| Drive-JEPA | 99.1 | 98.2 | 96.2 | 99.9 | 91.4 | 93.7 |
| ActWorld-JEPA | 99.0 | 98.4 | 96.1 | 99.9 | 92.2 | 94.1 |
| **Vision-language-action models** | | | | | | |
| UniVLA | 96.9 | 91.1 | 91.7 | 96.7 | 76.8 | 81.7 |
| OneVL | 98.5 | 96.9 | 95.8 | **100** | 82.2 | 88.8 |
| MindDrive | 98.4 | 97.0 | 95.1 | 99.9 | 82.8 | 88.9 |
| AutoVLA | 98.4 | 95.6 | **98.0** | 99.9 | 81.9 | 89.1 |
| DriveVLA-W0 | 98.7 | 99.1 | 95.3 | 99.3 | 83.3 | 90.2 |
| Qwen-Drive-1.0 | 98.6 | 98.2 | 95.9 | **100** | 84.8 | 90.7 |
| ReCogDrive | 97.9 | 97.3 | 94.9 | **100** | 87.3 | 90.8 |
| DriveWorld-VLA | 99.1 | 98.2 | 96.1 | **100** | 85.9 | 91.3 |
| DriveFine | 98.8 | 98.6 | 96.2 | **100** | 86.9 | 91.8 |
| ChainFlow-VLA | 98.8 | 98.6 | 96.1 | **100** | 90.8 | 93.6 |
| AUGUstus | 98.9 | 98.9 | 97.1 | **100** | 91.9 | 94.6 |
| **Additional data or test-time computation** | | | | | | |
| Centaur | **99.5** | 98.9 | **98.0** | **100** | 85.9 | 92.6 |
| RAP-DINO | 99.1 | 98.9 | 96.7 | **100** | 90.3 | 93.8 |
| DrivoR, +134k synthetic | 99.1 | 99.2 | 96.9 | **100** | 91.6 | 94.6 |
| DrivoR, +134k synthetic, + TOAD | 99.0 | 99.3 | 96.8 | **100** | 91.8 | 94.7 |
| DriveZero | 99.0 | 99.2 | 96.0 | **100** | **93.1** | 94.8 |
| ChainFlow-VLA, trained on trainval | 99.2 | 99.0 | 97.2 | 99.9 | 91.9 | 94.8 |
| FPD-Drive | 99.2 | 99.5 | 97.5 | 99.9 | 91.3 | 94.9 |
| DriveZero-Scale | 99.2 | 99.4 | 97.3 | 99.9 | 92.5 | 95.3 |
| FPD-Drive-Pro | 99.3 | 99.3 | 97.4 | **100** | **93.1** | **95.5** |
| DriveTTO | 99.3 | **99.6** | 97.3 | **100** | 92.9 | **95.5** |
| **This work** | | | | | | |
| **Final model, mean of four runs** | 98.1 | 98.6 | 97.5 | 99.1 | 89.0 | 91.8 ± 0.1 |
| **Best run of the final recipe** | 98.2 | 98.6 | 97.4 | 99.1 | 89.0 | 91.9 |

## navtest, EPDMS (NAVSIM v2)

Two blocks, which differ in the version of the devkit. In devkit 2.2, the human filter acts on the score. In devkits
2.0 to 2.1.2, before the fix, it changed only the reported sub-scores, and the score was computed without it. Values
whose devkit version could not be established are left out. The upper block is taken from DriveTTO, which states that
all its values use the corrected evaluator, and from the own tables of ActWorld-JEPA, MomWorld, GraphWorld and
MomADv2. AUGUstus reports the score with and without the filter for itself, TransFuser and DiffusionDrive (its human
driver: 94.5 and 90.3, as here), so these three methods appear in both blocks, each with the value of its convention.
Metis is left out although DriveTTO lists it (89.5), since its own table gives the human driver 90.3 (old convention).

| Method | NC ↑ | DAC ↑ | DDC ↑ | TLC ↑ | EP ↑ | TTC ↑ | LK ↑ | HC ↑ | EC ↑ | EPDMS ↑ |
|---|---|---|---|---|---|---|---|---|---|---|
| **Devkit 2.2, human filter in the score** | | | | | | | | | | |
| *Human driver* | 100 | 100 | 99.8 | 100 | 87.4 | 100 | 100 | 98.1 | 90.1 | 94.5 |
| TransFuser | 96.9 | 89.9 | 97.8 | 99.7 | 87.1 | 95.4 | 92.7 | 98.3 | 87.2 | 84.0 |
| DriveVLA-W0 | 98.4 | 95.2 | 99.4 | **99.9** | 86.6 | 97.9 | 97.8 | 98.3 | 82.7 | 86.9 |
| MomADv2 | 98.3 | 97.4 | **99.7** | 99.3 | 89.6 | 97.8 | 95.5 | **98.6** | **91.7** | 87.9 |
| DiffusionDrive | 98.2 | 96.2 | 99.5 | 99.8 | 87.4 | 97.3 | 96.9 | 98.4 | 87.7 | 88.2 |
| EponaV2 | 98.5 | 97.4 | 99.5 | **99.9** | 87.9 | 98.1 | 97.7 | 98.2 | 77.4 | 88.9 |
| Auto-JEPA | 98.5 | 98.7 | 98.3 | 99.7 | 90.5 | 97.9 | 94.7 | 97.8 | 75.2 | 89.1 |
| GraphWorld | 98.4 | 98.8 | 99.1 | 99.1 | 85.9 | 97.9 | 96.0 | 97.8 | 74.6 | 89.5 |
| DriveFuture | 98.8 | 99.1 | 99.6 | **99.9** | 86.6 | 98.4 | 96.4 | 98.3 | 74.8 | 89.9 |
| SparseDriveV2 | 98.1 | 98.1 | 99.6 | 99.8 | **91.1** | 97.3 | 96.9 | 98.2 | 78.4 | 90.1 |
| MomWorld | 98.1 | 98.1 | 99.5 | 99.8 | 88.9 | 98.2 | 96.1 | 98.3 | 90.6 | 90.1 |
| CLOVER | **99.4** | 99.3 | 99.5 | 99.8 | 86.9 | **98.9** | 95.2 | 98.2 | 75.5 | 90.4 |
| AUGUstus | 99.0 | 97.9 | **99.7** | **99.9** | 87.3 | 98.4 | 98.0 | 98.3 | 87.2 | 90.7 |
| SUV | 99.1 | 97.8 | **99.7** | 99.8 | 87.8 | 98.7 | **98.1** | 98.4 | 88.3 | 91.0 |
| ActWorld-JEPA | 98.7 | 98.7 | 99.1 | 99.8 | 88.7 | 98.2 | 97.7 | 97.9 | 85.0 | 91.6 |
| DriveTTO | 99.3 | **99.6** | **99.7** | 99.7 | 90.5 | **98.9** | 95.2 | 98.3 | 80.7 | **92.3** |
| **Final model, mean of four runs** | 98.1 | 98.3 | 99.4 | **99.9** | 88.8 | 97.5 | 95.4 | 98.2 | 91.3 | 90.6 ± 0.2 |
| **Best run of the final recipe** | 98.2 | 98.4 | 99.4 | **99.9** | 88.8 | 97.5 | 95.5 | 98.2 | **91.7** | 90.9 |
| **Devkit 2.0 to 2.1.2, human filter only in the sub-scores** | | | | | | | | | | |
| *Human driver* | 100 | 100 | 99.8 | 100 | 87.4 | 100 | 100 | 98.1 | 90.1 | 90.3 |
| TransFuser | 96.9 | 89.9 | 97.8 | 99.7 | 87.1 | 95.4 | 92.7 | 98.3 | 87.2 | 76.7 |
| LTF | 97.7 | 94.0 | 99.3 | 99.8 | 87.2 | 96.7 | 95.5 | 98.3 | 82.9 | 81.5 |
| LTF, + SimScale | 98.3 | 95.6 | 99.6 | 99.8 | 87.1 | 97.5 | 97.2 | 98.3 | 88.2 | 84.4 |
| DiffusionDrive | 98.2 | 96.2 | 99.5 | 99.8 | 87.4 | 97.3 | 96.9 | **98.4** | 87.7 | 84.7 |
| GTRS-Dense, ViT-L | **99.0** | 97.8 | 99.3 | **99.9** | 86.3 | **98.3** | 95.1 | 98.3 | 71.9 | 84.7 |
| Hydra-MDP++, ViT-L | 98.5 | 98.5 | 99.5 | 99.7 | 87.4 | 97.9 | 95.8 | 98.2 | 75.7 | 85.6 |
| DiffusionDrive, + SimScale | 98.5 | 97.1 | 99.6 | 99.8 | 87.4 | 97.8 | **98.0** | 98.3 | 87.5 | 85.9 |
| ZTRS, ViT-L | 98.2 | **99.1** | **99.7** | 99.8 | 86.9 | 97.5 | 96.6 | 98.2 | 78.2 | 86.2 |
| DriveSuprim, ViT-L | 98.4 | 98.6 | 99.6 | 99.8 | **90.5** | 97.8 | 97.0 | 98.3 | 78.6 | 87.1 |
| AUGUstus | **99.0** | 97.9 | **99.7** | **99.9** | 87.3 | 98.4 | **98.0** | 98.3 | 87.2 | 87.1 |
| **Final model, mean of four runs** | 98.1 | 98.3 | 99.4 | **99.9** | 88.8 | 97.5 | 95.4 | 98.2 | 91.3 | 87.3 ± 0.2 |
| **Best run of the final recipe** | 98.2 | 98.4 | 99.4 | **99.9** | 88.8 | 97.5 | 95.5 | 98.2 | **91.7** | **87.5** |

## navhard, two-stage EPDMS

Stage 1 contains the real scenes and stage 2 the synthetic scenes, and the EPDMS is given on the second row of each
method. Values marked with † are taken from the papers of DrivoR, TOAD and DriveZero, all other values from the public
leaderboard (accessed 29 November 2026), whose entries were all submitted after the fix of the human filter.

| Method | Stage | NC ↑ | DAC ↑ | DDC ↑ | TLC ↑ | EP ↑ | TTC ↑ | LK ↑ | HC ↑ | EC ↑ | EPDMS ↑ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Baselines** | | | | | | | | | | | |
| Constant velocity | 1 | 88.9 | 42.9 | 70.7 | 99.3 | 77.5 | 87.3 | 78.7 | 97.1 | 60.4 |  |
|  | 2 | 83.2 | 59.1 | 76.5 | 98.1 | 71.4 | 81.1 | 48.0 | 97.2 | 62.0 | 11.5 |
| Ego-status MLP | 1 | 93.2 | 55.8 | 86.7 | 99.3 | 81.2 | 92.2 | 83.6 | 97.6 | 77.8 |  |
|  | 2 | 77.2 | 51.9 | 74.4 | 98.3 | 77.1 | 75.1 | 40.9 | 97.8 | 79.9 | 14.2 |
| PDM-Closed, privileged † | 1 | 94.4 | 98.8 | 100 | 99.5 | 100 | 93.5 | 99.3 | 87.7 | 36.0 |  |
|  | 2 | 90.5 | 90.6 | 95.4 | 98.4 | 100 | 86.6 | 74.2 | 91.9 | 29.7 | 56.6 |
| **Learned planners trained on navtrain** | | | | | | | | | | | |
| LTF | 1 | 96.2 | 79.6 | 99.1 | 99.6 | 84.1 | 95.1 | 94.2 | 97.6 | **79.1** |  |
|  | 2 | 77.8 | 70.2 | 84.3 | 98.1 | 85.1 | 75.7 | 45.4 | 95.7 | 76.0 | 25.1 |
| LEAD-LTFv6 | 1 | 96.6 | 86.7 | 99.2 | 99.6 | 84.5 | 95.1 | 94.4 | **97.8** | 76.4 |  |
|  | 2 | 79.9 | 75.6 | 86.3 | 97.9 | 89.6 | 76.1 | 50.1 | 95.2 | 66.7 | 31.9 |
| NavFormer | 1 | 96.2 | 92.4 | 95.7 | 99.6 | 83.8 | 96.0 | 94.7 | 96.4 | 60.9 |  |
|  | 2 | 85.7 | 81.0 | 83.5 | 97.6 | **90.1** | 82.4 | 48.2 | 94.9 | 48.4 | 34.1 |
| iPad † | 1 | 96.2 | 94.9 | 96.8 | 99.6 | 82.0 | 95.8 | 94.2 | **97.8** | 42.2 |  |
|  | 2 | 83.6 | 83.2 | 84.8 | 97.7 | 85.4 | 79.7 | 46.8 | 95.2 | 38.9 | 34.7 |
| Hydra-MDP † | 1 | 98.4 | 94.2 | 99.6 | 99.8 | 82.7 | 98.0 | 95.8 | **97.8** | 66.2 |  |
|  | 2 | 85.2 | 82.5 | 89.7 | 98.5 | 85.2 | 82.5 | 50.7 | 95.4 | 47.7 | 40.9 |
| ActWorld-JEPA | 1 | 95.8 | 96.4 | 99.4 | 99.8 | **85.0** | 95.1 | **97.3** | 97.6 | 44.9 |  |
|  | 2 | 86.7 | 86.3 | 92.5 | **99.3** | 81.4 | 84.1 | 53.2 | 93.2 | 41.4 | 42.7 |
| GTRS-Dense † | 1 | 98.9 | 96.2 | 99.4 | 99.3 | 72.9 | 98.9 | 95.1 | 96.9 | 39.1 |  |
|  | 2 | 91.2 | 89.4 | 94.4 | 98.8 | 69.5 | 90.0 | 54.3 | 94.0 | 48.7 | 45.0 |
| GTRS-Aug † | 1 | 98.9 | 95.1 | 99.1 | 99.6 | 76.2 | 99.1 | 94.9 | 97.6 | 54.2 |  |
|  | 2 | 88.1 | 88.8 | 89.3 | 98.9 | 80.8 | 85.9 | 53.7 | 96.8 | 56.9 | 45.4 |
| ZTRS | 1 | 98.9 | 97.6 | **100** | **100** | 66.7 | 98.9 | 96.2 | 96.7 | 44.0 |  |
|  | 2 | 91.1 | 90.4 | 95.8 | 99.0 | 63.6 | 89.8 | **60.4** | 97.6 | 66.1 | 48.1 |
| DrivoR † | 1 | 98.8 | 95.1 | 98.9 | **100** | 72.6 | 98.7 | 94.0 | 97.6 | 73.3 |  |
|  | 2 | 90.2 | 88.4 | 91.9 | 98.6 | 70.0 | 88.0 | 50.1 | **98.5** | 76.2 | 48.3 |
| GuideFlow | 1 | 99.6 | 98.0 | 99.4 | 99.3 | 79.7 | 99.3 | 94.9 | 97.1 | 58.2 |  |
|  | 2 | 91.4 | 89.5 | 95.2 | 98.9 | 77.5 | 89.6 | 52.6 | 93.6 | 51.0 | 51.5 |
| **Additional data or test-time computation** | | | | | | | | | | | |
| RAP-DINO | 1 | 97.1 | 94.4 | 98.8 | 99.8 | 83.9 | 96.9 | 94.7 | 96.4 | 66.2 |  |
|  | 2 | 83.2 | 83.9 | 87.4 | 98.0 | 86.9 | 80.4 | 52.3 | 95.2 | 52.4 | 39.6 |
| GigaPixel † | 1 | 99.4 | 95.8 | 99.4 | 99.8 | 68.1 | **99.6** | 91.8 | 97.6 | 49.8 |  |
|  | 2 | 93.7 | 92.9 | 96.0 | 98.9 | 62.6 | 90.7 | 60.2 | 98.2 | 58.8 | 50.1 |
| DriveZero † | 1 | 98.7 | 98.9 | 99.9 | 99.8 | 79.5 | 98.7 | 95.8 | 97.6 | 51.6 |  |
|  | 2 | 90.5 | 89.2 | 94.6 | 98.6 | 81.2 | 88.3 | 57.2 | 94.5 | 41.3 | 51.5 |
| DrivoR, +65k synthetic † | 1 | 98.9 | 97.3 | 99.2 | 99.6 | 77.7 | 99.1 | 95.3 | 97.6 | 68.4 |  |
|  | 2 | 92.3 | 92.2 | 97.0 | 99.0 | 72.1 | 90.3 | 56.3 | 97.1 | 38.8 | 52.3 |
| SimScale, +185k synthetic | 1 | 99.6 | 99.1 | 99.9 | **100** | 69.6 | **99.6** | 95.8 | 95.6 | 28.4 |  |
|  | 2 | 94.5 | 94.2 | 95.8 | 99.2 | 75.8 | 92.8 | 60.1 | 96.1 | 43.2 | 53.2 |
| DrivoR, +134k synthetic | 1 | 99.1 | 98.2 | 99.3 | 99.8 | 75.4 | 98.7 | 94.9 | 97.6 | 70.2 |  |
|  | 2 | 92.3 | 91.6 | 97.3 | 99.1 | 75.7 | 90.6 | 56.1 | 98.4 | 44.7 | 54.6 |
| FPD-Drive | 1 | 99.3 | 98.4 | 99.7 | 99.6 | 78.0 | 99.1 | 96.0 | 97.3 | 50.7 |  |
|  | 2 | 94.2 | 93.5 | 95.9 | **99.3** | 79.8 | 92.1 | 59.8 | 94.8 | 41.4 | 55.9 |
| DrivoR, +134k synthetic, + TOAD | 1 | 99.1 | 98.7 | 99.3 | **100** | 74.7 | 98.9 | 93.3 | 97.6 | 66.7 |  |
|  | 2 | 93.8 | 94.0 | 97.3 | 98.9 | 74.0 | 92.2 | 57.4 | 97.8 | 47.1 | 56.5 |
| DriveZero-Scale | 1 | 98.7 | **99.3** | **100** | 99.3 | 76.7 | 98.4 | 95.3 | 96.9 | 44.4 |  |
|  | 2 | 94.4 | **95.4** | **97.7** | 98.4 | 76.1 | 92.5 | 60.0 | 95.7 | 44.0 | 56.8 |
| FPD-Drive-Pro | 1 | **99.8** | 98.0 | 99.9 | 99.8 | 77.0 | 99.3 | 96.2 | 97.3 | 59.6 |  |
|  | 2 | **95.4** | 92.8 | 95.1 | **99.3** | 80.5 | **93.5** | 59.0 | 96.8 | 47.1 | 58.1 |
| DriveTTO | 1 | 99.1 | 98.0 | 99.6 | **100** | 74.0 | 99.1 | 91.6 | 97.6 | 74.2 |  |
|  | 2 | 93.9 | 94.7 | 97.4 | **99.3** | 74.3 | 92.1 | 58.0 | 96.3 | 57.5 | **58.6** |
| **This work** | | | | | | | | | | | |
| **Final model, mean of four runs** | 1 | 95.2 | 94.5 | 99.6 | 99.8 | 76.2 | 94.8 | 94.1 | 96.6 | 76.9 |  |
|  | 2 | 86.1 | 86.3 | 92.3 | 98.4 | 75.6 | 84.5 | 54.3 | 95.8 | 78.2 | 43.5 ± 0.7 |
| **Best run of the final recipe** | 1 | 96.1 | 95.1 | 99.4 | 99.6 | 75.2 | 95.6 | 95.6 | 96.2 | 76.9 |  |
|  | 2 | 86.7 | 88.0 | 92.2 | 98.3 | 75.2 | 85.7 | 57.1 | 96.1 | **82.5** | 45.5 |
