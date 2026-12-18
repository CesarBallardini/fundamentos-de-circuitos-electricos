function problema_18_55()
  % Problema 18.55 (Alexander y Sadiku, 3.ª ed., sección 18.5): transformada y energía de una exponencial.
  % Señal f = 5e^(−(t − 2))u(t) = 5e²·e^(−t)u(t); F(ω) y energía total (en 1 Ω).
  % Planteo: La señal es 5e² e^(−t)u(t), una exponencial que empieza en t = 0 (el escalón no está corrido); |F|² =
  % 25e⁴/(1 + ω²) y W = (1/π) ∫ 25e⁴/(1 + ω²) dω de 0 a ∞ = 25e⁴/2.
  amplitud = 5 * exp(2);   % f = 5e² e^(−t)u(t), F = 5e²/(1 + jω)
  W = integral(@(w) amplitud^2 ./ (1 + w.^2), 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10) / pi;
  printf('F(ω) = %s\n', '$\dfrac{5e^{2}}{1 + j\omega}$');
  printf('W = %.6g J\n', W);
end
