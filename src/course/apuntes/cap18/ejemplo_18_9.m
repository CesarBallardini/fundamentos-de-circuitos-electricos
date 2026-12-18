function ejemplo_18_9()
  % Ejemplo 18.9 (Alexander y Sadiku, 3.ª ed., sección 18.5, pp. 833–834): energía en el tiempo y por Parseval.
  % v = 5e^(−3t)u(t) V sobre 10 Ω: W = (1/R) ∫ v² dt = (1/(Rπ)) ∫ 25/(9 + ω²) dω de 0 a ∞ (Parseval).
  % Respuesta del libro: 41.67 J (errata: multiplica por R en lugar de dividir); con la tensión dada, 0.4167 J.
  R = 10;   % Ω
  W_t = integral(@(t) (5 * exp(-3 * t)).^2 / R, 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  W_f = integral(@(w) 25 ./ (9 + w.^2), 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10) / (R * pi);
  printf('W en el tiempo = %.6g J\n', W_t);
  printf('W por Parseval = %.6g J\n', W_f);
end
