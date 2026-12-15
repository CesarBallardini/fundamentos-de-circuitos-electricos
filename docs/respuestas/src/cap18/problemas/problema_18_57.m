function problema_18_57()
  % Problema 18.57 (Alexander y Sadiku, 3.ª ed., sección 18.5): energía de una exponencial anticausal.
  % Corriente i = 2e^(t)u(−t) A; energía en 1 Ω y porcentaje en |ω| < 5 rad/s.
  % Planteo: W = ∫ 4e^(2t) dt de −∞ a 0 = 2; |I|² = 4/(1 + ω²), (1/π) ∫ 4/(1 + ω²) dω de 0 a 5 = (4/π) arctan 5, que
  % es el (2/π) arctan 5 de W.
  W = integral(@(t) (2 * exp(t)).^2, -Inf, 0, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  W_banda = integral(@(w) 4 ./ (1 + w.^2), 0, 5, 'AbsTol', 1e-12, 'RelTol', 1e-10) / pi;   % |I|² = 4/(1 + ω²)
  printf('W = %.6g J\n', W);
  printf('porcentaje en |ω| < 5 = %.6g %%\n', 100 * W_banda / W);
end
