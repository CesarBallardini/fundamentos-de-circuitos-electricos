function problema_18_52()
  % Problema 18.52 (Alexander y Sadiku, 3.ª ed., sección 18.5): integral de f² por Parseval.
  % F(ω) = 1/(3 + jω); J = ∫ f² dt.
  % Planteo: Parseval: J = (1/2π) ∫ dω/(9 + ω²) = (1/2π)(π/3) = 1/6 (o f = e^(−3t)u(t), ∫ e^(−6t) dt).
  J = integral(@(w) 1 ./ (9 + w.^2), -Inf, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10) / (2 * pi);   % |F|² = 1/(9 + ω²)
  printf('J = %.6g\n', J);
end
