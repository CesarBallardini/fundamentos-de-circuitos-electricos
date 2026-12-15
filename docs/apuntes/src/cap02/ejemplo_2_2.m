function ejemplo_2_2()
  % Ejemplo 2.2 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 34): ley de Ohm y potencia en un resistor.
  % Figura 2.8: fuente de 30 V conectada a un resistor de 5 kΩ, que tiene los 30 V.
  % Respuesta del libro: i = 6 mA, G = 0.2 mS, p = 180 mW.
  v = 30;    % V
  R = 5e3;   % Ω
  i = v / R;
  G = 1 / R;
  p = v * i;  % también i^2 R y v^2 G
  printf('i = %.6g mA\n', i * 1e3);
  printf('G = %.6g mS\n', G * 1e3);
  printf('p = %.6g mW\n', p * 1e3);
end
