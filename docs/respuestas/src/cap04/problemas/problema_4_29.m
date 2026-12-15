function problema_4_29()
  % Problema 4.29 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de tensión controlada por vo.
  % La fuente de 3 mA está en serie con el 1 kohm: vo = 3 mA por 1 kohm.
  vo = 3e-3 * 1e3;   % toda la corriente de la fuente por el 1 kohm
  printf('vo = %.6g V\n', vo);
end
