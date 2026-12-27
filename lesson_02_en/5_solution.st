(* Fill pump for a 200 L tank, manual or automatic. Solution: stop the pump on a broken sensor wire (below 3.6 mA). *)
FUNCTION_BLOCK PumpControl
  VAR_INPUT
    level      : REAL;   (* measured level, 0..100 % *)
    setpoint      : REAL;   (* setpoint, % *)
    auto_mode  : BOOL;
    manual_cmd : BOOL;   (* pump button in manual *)
    sensor_mA  : REAL := 12.0;   (* 4-20 mA level sensor current *)
  END_VAR
  VAR_OUTPUT
    pump  : BOOL;
    trip : BOOL;       (* overflow interlock tripped *)
  END_VAR
  (* Mode logic *)
  IF auto_mode THEN
    IF level < setpoint - 5.0 THEN pump := TRUE;
    ELSIF level > setpoint + 5.0 THEN pump := FALSE;
    END_IF;
  ELSE
    pump := manual_cmd;
  END_IF;
  (* Overflow interlock: trip 95, reset below 90 *)
  IF level >= 95.0 THEN
    trip := TRUE;
  ELSIF level < 90.0 THEN
    trip := FALSE;
  END_IF;
  IF trip OR sensor_mA < 3.6 THEN
    pump := FALSE;
  END_IF;
END_FUNCTION_BLOCK

(* Fake tank: 200 L, pump 40 L/min, drain 2 L/min. One call = 1 second. *)
FUNCTION_BLOCK Tank
  VAR_INPUT pump : BOOL; END_VAR
  VAR_OUTPUT level : REAL := 60.0; overflow : BOOL; starts : INT; END_VAR
  VAR last : BOOL; END_VAR
  IF pump THEN level := level + 40.0 / 60.0 / 200.0 * 100.0; END_IF;
  level := level - 2.0 / 60.0 / 200.0 * 100.0;
  IF level >= 100.0 THEN level := 100.0; overflow := TRUE; END_IF;
  IF pump AND NOT last THEN starts := starts + 1; END_IF;
  last := pump;
END_FUNCTION_BLOCK

PROGRAM Main
  VAR ctrl : PumpControl; tank1 : Tank; auto_mode : BOOL := FALSE; manual_cmd : BOOL := TRUE; level : REAL; pump : BOOL; trip : BOOL; END_VAR
  ctrl(level := tank1.level, setpoint := 60.0, auto_mode := auto_mode, manual_cmd := manual_cmd);
  tank1(pump := ctrl.pump);
  level := tank1.level; pump := ctrl.pump; trip := ctrl.trip;
END_PROGRAM
