function problema_de_practica_7_7()
  % Problema de práctica 7.7 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 272): una forma de onda con rampas.
  % Figura 7.39: salto a 2 A en t = 0, pendiente −2 A/s hasta t = 2 s, pendiente 2 A/s hasta t = 3 s, luego cero.
  % Respuesta del libro: 2u(t) − 2r(t) + 4r(t − 2) − 2r(t − 3).
  u = @(t) double(t > 0);
  r = @(t) t .* u(t);
  i = @(t) 2 * u(t) - 2 * r(t) + 4 * r(t - 2) - 2 * r(t - 3);
  for t = [-1 0.5 2 2.5 4]
    printf('i(%g s) = %.6g A\n', t, i(t));
  end
end
