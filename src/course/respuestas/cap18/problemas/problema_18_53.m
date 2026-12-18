function problema_18_53()
  % Problema 18.53 (Alexander y Sadiku, 3.ª ed., sección 18.5): integral de |F|² por Parseval.
  % Señal f = e^(−2|t|); J = ∫ |F(ω)|² dω.
  % Planteo: Parseval: J = 2π ∫ f² dt = 2π·2 ∫ e^(−4t) dt de 0 a ∞ = π (F = 4/(4 + ω²)).
  J = integral(@(w) 16 ./ (4 + w.^2).^2, -Inf, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);   % F = 4/(4 + ω²)
  printf('J = %.6g\n', J);
end
