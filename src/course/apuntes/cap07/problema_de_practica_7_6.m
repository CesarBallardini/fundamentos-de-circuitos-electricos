function problema_de_practica_7_6()
  % Problema de práctica 7.6 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 270): un pulso doble y su integral.
  % Figura 7.33: i = 10 entre 0 y 2, −10 entre 2 y 4, cero fuera; q(t) es la integral de i desde −∞.
  % Respuesta del libro: 10[u(t) − 2u(t − 2) + u(t − 4)], 10[r(t) − 2r(t − 2) + r(t − 4)] (figura 7.34).
  u = @(t) double(t > 0);
  r = @(t) t .* u(t);
  i = @(t) 10 * (u(t) - 2 * u(t - 2) + u(t - 4));
  q = @(t) 10 * (r(t) - 2 * r(t - 2) + r(t - 4));
  for t = [1 3 5]
    printf('i(%g) = %.6g A\n', t, i(t));
  end
  for t = [1 2 3 4 6]
    printf('q(%g) = %.6g C\n', t, q(t));
  end
end
