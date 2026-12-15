function problema_10_27()
  % Problema 10.27 (Alexander y Sadiku, 3.ª ed., sección 10.3): corrientes de malla con dos fuentes.
  % Mallas en sentido horario: incógnitas [I1; I2].
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  A = [10i - 20i,  20i;                       % malla 1
       20i,        40 - 20i];                 % malla 2
  x = A \ [pol(40, 30); -50];
  I1 = x(1);
  I2 = x(2);
  printf('I1 = %.6g%+.6gj A\n', partes(I1));
  printf('I2 = %.6g%+.6gj A\n', partes(I2));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
