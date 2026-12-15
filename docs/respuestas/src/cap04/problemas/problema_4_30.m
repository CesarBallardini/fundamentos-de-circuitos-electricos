function problema_4_30()
  % Problema 4.30 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de corriente controlada por ix.
  % 0.7 ix con 10 ohm -> 7 ix en serie con 70 ohm; LCK en b con ix = (12 - vb)/24.
  A = [-(1/30 + 1/70), 1 + 7/70;   % LCK en b
       1/24,           1];         % rama de la fuente
  x = A \ [0; 12/24];
  printf('ix = %.6g A\n', x(2));
end
