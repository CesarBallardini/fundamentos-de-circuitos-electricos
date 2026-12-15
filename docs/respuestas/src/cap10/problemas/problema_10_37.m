function problema_10_37()
  % Problema 10.37 (Alexander y Sadiku, 3.ª ed., sección 10.3): corrientes de los cables de una carga en delta.
  % Mallas en sentido horario [IA; IB; IC]; cables: I1 = IA, I2 = IB - IA, I3 = -IB.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Z = 80 - 35i;
  A = [Z,   0,   -Z;                          % malla A
       0,   Z,   -Z;                          % malla B
       -Z,  -Z,  3*Z];                        % malla C
  x = A \ [pol(120, -90); -pol(120, -30); 0];
  IA = x(1); IB = x(2);
  printf('I1 = %.6g%+.6gi A\n', partes(IA));
  printf('I2 = %.6g%+.6gi A\n', partes(IB - IA));
  printf('I3 = %.6g%+.6gi A\n', partes(-IB));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
