function problema_de_practica_14_17()
  % Problema de práctica 14.17 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 659): el sintonizador de FM.
  % C = 1/(4π²f0²L) con L = 4 µH, en los extremos de la banda de FM.
  % Respuesta del libro: de 0.543 pF a 0.818 pF.
  L = 4e-6;
  capacidad = @(f0) 1 / (4 * pi^2 * f0^2 * L);
  printf('C en 108 MHz = %.6g pF\n', capacidad(108e6) * 1e12);
  printf('C en 88 MHz = %.6g pF\n', capacidad(88e6) * 1e12);
  printf('f0 con la C menor = %.6g MHz\n', 1 / (2 * pi * sqrt(L * capacidad(108e6))) / 1e6);
  printf('f0 con la C mayor = %.6g MHz\n', 1 / (2 * pi * sqrt(L * capacidad(88e6))) / 1e6);
end
