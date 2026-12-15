function problema_1_16()
  % Problema 1.16 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): potencia y energía por tramos.
  % Figura 1.27: p = v i por tramos (rectas); W = ∫ p dt por trapecios.
  % p(t) en mW en los extremos de cada tramo: i = 30t mA con v = 5 V; i = 120 - 30t mA con v = -5 V.
  W_02 = trapz([0, 2], [5*0, 5*60]);     % mJ
  W_24 = trapz([2, 4], [-5*60, -5*0]);   % mJ
  printf('a) p(t) = %s\n', '$150t$ mW en 0–2 s, $150t-600$ mW en 2–4 s, 0 después');
  printf('W de 0 a 2 s = %.6g mJ\n', W_02);
  printf('W de 2 a 4 s = %.6g mJ\n', W_24);
  printf('b) W = %.6g mJ\n', W_02 + W_24);
end
