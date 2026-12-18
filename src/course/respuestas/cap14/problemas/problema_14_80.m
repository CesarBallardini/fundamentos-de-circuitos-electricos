function problema_14_80()
  % Problema 14.80 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalamiento y Thevenin con una fuente dependiente.
  % R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf); ZTh = (sL + R)/(1 + s²LC + 0.5sRC) en s = j1e4.
  Km = 200;
  Kf = 1e4;
  R = 2 * Km;
  L = 1 * Km / Kf;
  C = 0.5 / (Km * Kf);
  s = 1i * 1e4;
  ZTh = (s * L + R) / (1 + s^2 * L * C + 0.5 * s * R * C);
  printf('a) R'' = %.6g Ω\n', R);
  printf('a) L'' = %.6g H\n', L);
  printf('a) C'' = %.6g F\n', C);
  printf('b) ZTh = %s Ω\n', lista_compleja(ZTh));
end

function texto = lista_compleja(z)
  % Los complejos separados por comas, como a+bj con 6 cifras, sin las partes menores que 1e-9 del módulo.
  re = real(z);
  im = imag(z);
  re(abs(re) < 1e-9 * abs(z)) = 0;
  im(abs(im) < 1e-9 * abs(z)) = 0;
  texto = strjoin(arrayfun(@(a, b) sprintf('%.6g%+.6gj', a, b), re, im, 'UniformOutput', false), ', ');
end
