function problema_2_4()
  % Problema 2.4 (Alexander y Sadiku, 3.ª ed., sección 2.2): un interruptor que elige el resistor.
  % Ley de Ohm con el único resistor conectado en cada posición (figura 2.68).
  v = 3;   % V
  printf('a) i = %.6g mA\n', v / 100 * 1e3);
  printf('b) i = %.6g mA\n', v / 150 * 1e3);
end
