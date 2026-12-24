function problema_de_practica_10_5()
  % Problema de práctica 10.5 (Alexander y Sadiku, 3.ª ed., sección 10.4, p. 422): superposición.
  % Figura 10.8: Io = Io' (fuente de 10∠30° V sola) + Io'' (fuente de 2∠0° A sola).
  % Respuesta del libro: Io = 1.194∠65.45° A.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  E = 10 * exp(1i * 30 * pi / 180);
  Zi = 8 - 2i;
  Zp = par([4i, Zi]);
  VM1 = E * Zp / (6 + Zp);
  VM2 = 2 * par([6, 4i, Zi]);
  printf('Io con la fuente de tensión = %.6g%+.6gj A\n', partes(VM1 / Zi));
  printf('Io con la fuente de corriente = %.6g%+.6gj A\n', partes(VM2 / Zi));
  printf('Io = %.6g%+.6gj A\n', partes((VM1 + VM2) / Zi));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
