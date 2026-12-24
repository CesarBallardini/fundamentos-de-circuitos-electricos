function problema_de_practica_10_4()
  % Problema de práctica 10.4 (Alexander y Sadiku, 3.ª ed., sección 10.3, p. 421): un superlazo en un puente.
  % Figura 10.11: lazos 1, 2 y 3 en sentido horario; superlazo 2-3 con I3 - I2 = 2 A; Io = I1.
  % Respuesta del libro: Io = 5.075∠5.943° A.
  Z = [15 - 4i,  4i,  -5;       % lazo 1
       -5 + 4i,  4i,  5 - 6i;   % superlazo
       0,        -1,  1];       % fuente de corriente
  x = Z \ [50; 0; 2];
  printf('I2 = %.6g%+.6gj A\n', partes(x(2)));
  printf('I3 = %.6g%+.6gj A\n', partes(x(3)));
  printf('Io = %.6g%+.6gj A\n', partes(x(1)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
