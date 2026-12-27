TEST 'Pump left on in manual for 10 min: no overflow'
  VAR ctrl : PumpControl; tank1 : Tank; i : INT; END_VAR
  FOR i := 1 TO 600 DO
    ctrl(level := tank1.level, setpoint := 60.0,
         auto_mode := FALSE, manual_cmd := TRUE);
    tank1(pump := ctrl.pump);
  END_FOR;
  ASSERT_FALSE(tank1.overflow);
END_TEST

TEST 'Pump starts no more than 5 times in 10 min'
  VAR ctrl : PumpControl; tank1 : Tank; i : INT; END_VAR
  FOR i := 1 TO 600 DO
    ctrl(level := tank1.level, setpoint := 60.0,
         auto_mode := FALSE, manual_cmd := TRUE);
    tank1(pump := ctrl.pump);
  END_FOR;
  ASSERT_LE(tank1.starts, 5);
END_TEST

TEST 'Auto mode still holds about 60 %'
  VAR ctrl : PumpControl; tank1 : Tank; i : INT; END_VAR
  FOR i := 1 TO 600 DO
    ctrl(level := tank1.level, setpoint := 60.0,
         auto_mode := TRUE, manual_cmd := FALSE);
    tank1(pump := ctrl.pump);
  END_FOR;
  ASSERT_GE(tank1.level, 54.0);
  ASSERT_LE(tank1.level, 66.0);
END_TEST
