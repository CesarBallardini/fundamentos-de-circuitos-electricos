function problema_18_56()
  % Problema 18.56 (Alexander y Sadiku, 3.ª ed., sección 18.5): energía total y en una banda.
  % Tensión v = t e^(−2t)u(t) V sobre 1 Ω; energía total y fracción en |ω| ≤ 2 rad/s.
  % Planteo: W = ∫ t²e^(−4t) dt = 2/4³; |V|² = 1/(4 + ω²)², y (1/π) ∫ dω/(4 + ω²)² de 0 a 2 = (1/16π)(π/4 + ½), así
  % que la fracción es ½ + 1/π.
  W = integral(@(t) (t .* exp(-2 * t)).^2, 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  W_banda = integral(@(w) 1 ./ (4 + w.^2).^2, 0, 2, 'AbsTol', 1e-12, 'RelTol', 1e-10) / pi;   % |V|² = 1/(4 + ω²)²
  printf('W = %.6g J\n', W);
  printf('fracción en |ω| ≤ 2 = %.6g\n', W_banda / W);
end
