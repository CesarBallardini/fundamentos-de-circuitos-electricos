function problema_3_6()
  % Problema 3.6 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo con una fuente de 10 V.
  % Supernodo vo–R con vo − vR = 10 (figura 3.55).
  vo = (12/4 + 10/2) / (1/4 + 1/6 + 1/2);   % LCK en el supernodo vo–R
  printf('vo = %.6g V\n', vo);
  printf('I1 = %.6g A\n', (vo - 12)/4);
  printf('I2 = %.6g A\n', vo/6);
  printf('I3 = %.6g A\n', (vo - 10)/2);
end
