function problema_14_25()
  % Problema 14.25 (Alexander y Sadiku, 3.ª ed., sección 14.5): impedancia de un RLC en serie alrededor de ω0.
  % Z = R + j(ωL − 1/ωC) con R = 2 kΩ, L = 40 mH, C = 1 µF, en ω0·[1/4 1/2 1 2 4].
  R = 2e3;
  L = 40e-3;
  C = 1e-6;
  omega0 = 1 / sqrt(L * C);
  w = omega0 * [0.25 0.5 1 2 4];
  Z = R + 1i * (w * L - 1 ./ (w * C));
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 = %s Ω\n', lista_compleja(Z));
end

function texto = lista_compleja(z)
  % Los complejos separados por comas, como a+bj con 6 cifras, sin las partes menores que 1e-9 del módulo.
  re = real(z);
  im = imag(z);
  re(abs(re) < 1e-9 * abs(z)) = 0;
  im(abs(im) < 1e-9 * abs(z)) = 0;
  texto = strjoin(arrayfun(@(a, b) sprintf('%.6g%+.6gj', a, b), re, im, 'UniformOutput', false), ', ');
end
