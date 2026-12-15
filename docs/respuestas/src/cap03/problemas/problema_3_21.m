function problema_3_21()
  % Problema 3.21 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente controlada en serie con un resistor.
  % v2 = 3 mA · 1 kΩ; LCK en v1 con vX = v2 − 3vo (figura 3.70).
  v2 = 3e-3*1e3;   % toda la corriente de la fuente baja por el 1 kΩ
  vX = v2 - 3*v2;   % la fuente controlada, con vo = v2
  v1 = (3e-3 + v2/4e3 + vX/2e3) / (1/4e3 + 1/2e3);   % LCK en v1
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
end
