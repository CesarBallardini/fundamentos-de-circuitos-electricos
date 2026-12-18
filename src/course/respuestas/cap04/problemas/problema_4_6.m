function problema_4_6()
  % Problema 4.6 (Alexander y Sadiku, 3.ª ed., sección 4.2): tabla de un circuito lineal.
  % Linealidad: Vo = k Vs con k = 4/12.
  k = 4 / 12;   % primer experimento: Vo/Vs
  printf('experimento 2: Vs = %.6g V\n', 16 / k);
  printf('experimento 3: Vo = %.6g V\n', 1 * k);
  printf('experimento 4: Vs = %.6g V\n', -2 / k);
end
