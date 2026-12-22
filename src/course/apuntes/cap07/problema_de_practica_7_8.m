function problema_de_practica_7_8()
  % Problema de práctica 7.8 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 273): una función por tramos.
  % h = 0 (t < 0), 4 (0 < t < 2), 6 − t (2 < t < 6), 0 (t > 6).
  % Respuesta del libro: 4u(t) − r(t − 2) + r(t − 6).
  u = @(t) double(t > 0);
  r = @(t) t .* u(t);
  h = @(t) 4 * u(t) - r(t - 2) + r(t - 6);
  for t = [-1 1 2 4 7]
    printf('h(%g) = %.6g\n', t, h(t));
  end
  t = (-100:800) / 100;
  t = t(~ismember(round(100 * t), [0 200 600]));   % sin los puntos de salto
  tramos = 4 * (t > 0 & t < 2) + (6 - t) .* (t > 2 & t < 6);
  printf('diferencia máxima = %.6g\n', max(abs(h(t) - tramos)));
end
