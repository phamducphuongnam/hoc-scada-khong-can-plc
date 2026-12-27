TEST 'Sensor wire broken (0 mA, reads 0 %): pump stops, no overflow'
  VAR ctrl : PumpControl; tank1 : Tank; i : INT; END_VAR
  FOR i := 1 TO 600 DO
    ctrl(level := 0.0, setpoint := 60.0,
         auto_mode := FALSE, manual_cmd := TRUE, sensor_mA := 0.0);
    tank1(pump := ctrl.pump);
  END_FOR;
  ASSERT_FALSE(tank1.overflow);
  ASSERT_FALSE(ctrl.pump);
END_TEST
