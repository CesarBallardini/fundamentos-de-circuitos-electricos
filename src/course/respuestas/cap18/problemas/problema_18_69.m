function problema_18_69()
  % Problema 18.69 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía que pasa un pasabajas ideal.
  % F = 20/(4 + jω) a través de un pasabajas ideal de 2 rad/s.
  % Planteo: |F|² = 400/(16 + ω²); la fracción es ∫ de 0 a 2 sobre ∫ de 0 a ∞ = (¼ arctan ½)/(π/8).
  F2 = @(w) 400 ./ (16 + w.^2);   % |F(ω)|² de F = 20/(4 + jω)
  printf('fracción = %.6g\n', integral(F2, 0, 2, 'AbsTol', 1e-12, 'RelTol', 1e-10) / integral(F2, 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10));
end
