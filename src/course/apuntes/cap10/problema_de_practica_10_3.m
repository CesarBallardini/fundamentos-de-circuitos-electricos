function problema_de_practica_10_3()
  % Problema de práctica 10.3 (Alexander y Sadiku, 3.ª ed., sección 10.3, p. 418): análisis de lazo.
  % Figura 10.8: lazos en sentido horario, I3 = -2 A (la fuente apunta contra el lazo 3), Io = -I1.
  % Respuesta del libro: Io = 1.194∠65.45° A.
  E = 10 * exp(1i * 30 * pi / 180);
  I3 = -2;
  Z = [8 + 2i,  -4i;
       -4i,     6 + 4i];
  x = Z \ [0; -E + 6 * I3];
  VM = (2 + E / 6) / (1 / (8 - 2i) + 1 / (4i) + 1 / 6);   % comprobación nodal
  printf('I1 = %.6g%+.6gj A\n', partes(x(1)));
  printf('I2 = %.6g%+.6gj A\n', partes(x(2)));
  printf('Io = %.6g%+.6gj A\n', partes(-x(1)));
  printf('Io por análisis nodal = %.6g%+.6gj A\n', partes(VM / (8 - 2i)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
