function ejemplo_1_10()
  % Ejemplo 1.10 (Alexander y Sadiku, 3.ª ed., sección 1.8, pp. 21–22): corriente por el resistor de 8 Ω.
  % Planteo por lazos: incógnitas [iA; iB], ambas en sentido horario; i8 = iA - iB.
  % Respuesta del libro: i8 = 0.25 A, v1 = 2 V; i1 = -1.5 A e i3 = 1.25 A. La suma de las potencias es cero.
  A = [2 + 8, -8;       % lazo A: -5 + 2 iA + 8 (iA - iB) = 0
       -8,     8 + 4];  % lazo B: 8 (iB - iA) + 4 iB - 3 = 0
  b = [5; 3];
  x = A \ b;
  iA = x(1); iB = x(2);
  i8 = iA - iB;
  P = [2*iA^2, 8*i8^2, 4*iB^2, 5*(-iA), 3*(-iB)];   % R 2, 8 y 4 Ω, fuentes de 5 V y 3 V
  suma = round(sum(P)*1e9)/1e9 + 0;                 % sin el ruido de redondeo (ni -0)
  printf('i8 = %.6g A\n', i8);
  printf('v1 = %.6g V\n', 8 * i8);
  printf('i1 = %.6g A\n', -iA);
  printf('i3 = %.6g A\n', iB);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
