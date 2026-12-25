function ejemplo_14_17()
  % Ejemplo 14.17 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 659): el capacitor de un sintonizador de AM.
  % C = 1/(4π²f0²L) con L = 1 µH, en los extremos de la banda de AM (figura 14.63).
  % Respuesta del libro: de 9.9 nF (1600 kHz) a 86.9 nF (540 kHz).
  L = 1e-6;
  capacidad = @(f0) 1 / (4 * pi^2 * f0^2 * L);
  printf('C en 1600 kHz = %.6g nF\n', capacidad(1600e3) * 1e9);
  printf('C en 540 kHz = %.6g nF\n', capacidad(540e3) * 1e9);
  printf('f0 con la C menor = %.6g kHz\n', 1 / (2 * pi * sqrt(L * capacidad(1600e3))) / 1e3);
  printf('f0 con la C mayor = %.6g kHz\n', 1 / (2 * pi * sqrt(L * capacidad(540e3))) / 1e3);
end
