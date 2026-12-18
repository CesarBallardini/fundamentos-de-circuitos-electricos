function problema_2_71()
  % Problema 2.71 (Alexander y Sadiku, 3.ª ed., sección 2.8): la carga que toma 1 A.
  % Ley de Ohm en la malla: RL = Vs/iL - R1 (figura 2.131).
  RL = 30 / 1 - 20;   % RL = Vs/iL - R1
  printf('RL = %.6g Ω\n', RL);
end
