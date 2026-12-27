# Lesson 2: The interlock was correct, and the tank still overflowed

1. Install a C++ compiler (`g++`). Mac: `xcode-select --install`. Linux: `sudo apt install g++`.
2. Download STruC++ 1.0.0: https://github.com/Autonomy-Logic/STruCpp/releases/tag/v1.0.0
3. Run:

```
strucpp 1_interlock_wrong_place.st --test tests.st        # fails: the tank overflows
strucpp 2_short_cycling.st         --test tests.st        # fails: 25 pump starts
strucpp 3_correct.st               --test tests.st        # all pass
strucpp 4_exercise.st              --test sensor_test.st  # fails: this is your job
```

Exercise: in `4_exercise.st`, stop the pump when `sensor_mA` drops below 3.6 (broken 4-20 mA wire). Then run `tests.st` again too. Solution: `5_solution.st`.

This is a simulated tank for learning. Do not load it into a real machine. Tested on macOS (26 Dec 2026), not yet on Windows or Linux.
