function ejemplo_14_15()
  % Ejemplo 14.15 (Alexander y Sadiku, 3.ª ed., sección 14.10, pp. 652–653): respuesta en frecuencia de un pasabajas RC.
  % H = R2/(R1 + R2 + jωR1R2C) = 1/(9 + j16π·10⁻³ f), con R1 = 8 kΩ, R2 = 1 kΩ, C = 1 µF (figura 14.50).
  % Respuesta del libro: H(0) = 1/9 y fc = 179.05 Hz.
  R1 = 8e3;
  R2 = 1e3;
  C = 1e-6;
  a = (R1 + R2) / R2;   % H = 1/(a + j b f)
  b = 2 * pi * R1 * C;
  printf('H(0) = %.6g\n', 1 / a);
  printf('fc = %.6g Hz\n', a / b);
end
