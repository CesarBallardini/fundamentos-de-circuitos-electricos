function problema_2_18()
  % Problema 2.18 (Alexander y Sadiku, 3.ª ed., sección 2.4): corriente y tensión en una malla.
  % LTK en la malla de la figura 2.82; Vab por la rama de 5 Ω y 8 V.
  I = (30 + 10 - 8) / (3 + 5);   % A
  printf('I = %.6g A\n', I);
  printf('Vab = %.6g V\n', 8 + 5 * I);
end
