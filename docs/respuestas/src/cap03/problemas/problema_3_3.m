function problema_3_3()
  % Problema 3.3 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un solo nodo con cuatro resistores.
  % LCK en vo y ley de Ohm (figura 3.52).
  vo = (10 - 2) / (1/10 + 1/20 + 1/30 + 1/60);   % LCK en vo
  printf('I1 = %.6g A\n', vo/10);
  printf('I2 = %.6g A\n', vo/20);
  printf('I3 = %.6g A\n', vo/30);
  printf('I4 = %.6g A\n', vo/60);
  printf('vo = %.6g V\n', vo);
end
