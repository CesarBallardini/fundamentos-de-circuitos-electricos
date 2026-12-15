function ejemplo_2_8()
  % Ejemplo 2.8 (Alexander y Sadiku, 3.ª ed., sección 2.4): ley de Ohm y leyes de Kirchhoff (figura 2.27).
  % Planteo por lazos: incógnitas [iA; iB], horarias; i1 = iA, i2 = iA - iB, i3 = iB.
  % Respuesta del libro: i1 = 3 A, i2 = 2 A, i3 = 1 A, v1 = 24 V, v2 = v3 = 6 V. La suma de potencias es cero.
  A = [8 + 3, -3;      % lazo 1: -30 + 8 iA + 3 (iA - iB) = 0
       -3,     3 + 6]; % lazo 2: 3 (iB - iA) + 6 iB = 0
  b = [30; 0];
  x = A \ b;
  i1 = x(1); i2 = x(1) - x(2); i3 = x(2);
  P = [8*i1^2, 3*i2^2, 6*i3^2, 30*(-i1)];   % R 8 Ω, R 3 Ω, R 6 Ω, fuente de 30 V
  suma = round(sum(P)*1e9)/1e9 + 0;         % sin el ruido de redondeo (ni -0)
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('v1 = %.6g V\n', 8*i1);
  printf('v2 = %.6g V\n', 3*i2);
  printf('v3 = %.6g V\n', 6*i3);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
