function problema_10_24()
  % Problema 10.24 (Alexander y Sadiku, 3.ª ed., sección 10.3): el circuito del problema 10.2 por mallas.
  % Mallas en sentido horario: incógnitas [I1; I2].
  A = [2 - 5i,  5i;                           % malla 1
       5i,      -5i + 4i];                    % malla 2
  x = A \ [4; 0];
  I1 = x(1);
  I2 = x(2);
  Vo = 4i * I2;
  printf('I1 = %.6g%+.6gj A\n', partes(I1));
  printf('I2 = %.6g%+.6gj A\n', partes(I2));
  printf('Vo = %.6g%+.6gj V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
