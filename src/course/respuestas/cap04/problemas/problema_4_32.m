function problema_4_32()
  % Problema 4.32 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de corriente controlada por ix entre dos nodos.
  % 0.5 ix con 10 ohm -> 5 ix en serie con 10 ohm y el 40 ohm; LCK en b con ix = (60 - vb)/15.
  A = [2/50, 5/50 - 1;   % LCK en b
       1/15, 1];         % rama de la fuente
  x = A \ [0; 60/15];
  printf('ix = %.6g A\n', x(2));
end
