function ejemplo_2_6()
  % Ejemplo 2.6 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK con una fuente dependiente (figura 2.23).
  % Planteo por lazos: incógnitas [i; vo], con la variable de control vo como incógnita más.
  % Respuesta del libro: i = -8 A, vo = 48 V. La suma de las potencias absorbidas es cero.
  A = [4 + 6, 2;    % lazo: -12 + 4 i + 2 vo - 4 + 6 i = 0
       6,     1];   % control: vo = -6 i
  b = [12 + 4; 0];
  x = A \ b;
  i = x(1); vo = x(2);
  P = [4*i^2, 6*i^2, 12*(-i), 2*vo*i, 4*(-i)];   % R 4 Ω, R 6 Ω, 12 V, 2vo, 4 V
  suma = round(sum(P)*1e9)/1e9 + 0;              % sin el ruido de redondeo (ni -0)
  printf('i = %.6g A\n', i);
  printf('vo = %.6g V\n', vo);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
