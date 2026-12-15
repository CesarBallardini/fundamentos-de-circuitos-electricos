function problema_2_1()
  % Problema 2.1 (Alexander y Sadiku, 3.ª ed., sección 2.2): corriente en un resistor.
  % Ley de Ohm: i = v/R, con 16 V sobre 5 kΩ.
  v = 16;    % V
  R = 5e3;   % Ω
  printf('i = %.6g mA\n', v / R * 1e3);
end
