function problema_3_4()
  % Problema 3.4 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): dos nodos acoplados por una fuente de corriente.
  % LCK en A y en B por separado (figura 3.53).
  va = (4 + 2) / (1/5 + 1/10);   % LCK en A: entran 4 A y 2 A
  vb = (5 - 2) / (1/10 + 1/5);   % LCK en B: entran 5 A y salen 2 A
  printf('I1 = %.6g A\n', va/5);
  printf('I2 = %.6g A\n', va/10);
  printf('I3 = %.6g A\n', vb/10);
  printf('I4 = %.6g A\n', vb/5);
end
