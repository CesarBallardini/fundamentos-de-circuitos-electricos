function problema_11_76()
  % Problema 11.76 (Alexander y Sadiku, 3.ª ed., sección 11.9): lectura de un wattímetro entre dos fuentes.
  % Ibc = −Is; nodal en b; P = Re(Vb Ibc*).
  Is = 3 * exp(1i * deg2rad(30));   % A rms
  Z1 = 4 - 3i;                      % 4 Ω y -j3 Ω
  Ibc = -Is;                        % la única salida de c es la fuente
  Vb = (12 / Z1 - Ibc) / (1 / Z1 + 1 / 2i + 1 / 8);   % nodal en b
  printf('P wattímetro = %.6g W\n', real(Vb * conj(Ibc)));
end
