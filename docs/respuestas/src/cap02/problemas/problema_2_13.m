function problema_2_13()
  % Problema 2.13 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK con cuatro incógnitas.
  % LCK en los nodos TR, n3, n2 y TL de la figura 2.77.
  I4 = 2 - 4;     % nodo TR
  I3 = 7 + I4;    % nodo n3
  I2 = -7 - 3;    % nodo n2
  I1 = 2 - I2;    % nodo TL
  printf('I1 = %.6g A\n', I1);
  printf('I2 = %.6g A\n', I2);
  printf('I3 = %.6g A\n', I3);
  printf('I4 = %.6g A\n', I4);
end
