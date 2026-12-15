function problema_3_85()
  % Problema 3.85 (Alexander y Sadiku, 3.ª ed., sección 3.9): máxima potencia en un altavoz.
  % dp/dRL = V²(9 − RL)/(9 + RL)³ = 0 da RL = 9 Ω.
  Rint = 9;   % Ω, resistencia interna del amplificador
  RL = Rint;   % dp/dRL = V²(Rint − RL)/(Rint + RL)³ se anula en RL = Rint
  printf('RL = %.6g Ω\n', RL);
end
