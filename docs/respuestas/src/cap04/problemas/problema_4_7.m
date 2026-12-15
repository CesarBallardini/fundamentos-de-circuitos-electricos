function problema_4_7()
  % Problema 4.7 (Alexander y Sadiku, 3.ª ed., sección 4.2): linealidad suponiendo Vo = 1 V.
  % Se supone Vo = 1 V y se recorre la escalera hacia la fuente; Vo = 4/vs por linealidad.
  vo = 1;               % valor supuesto
  i_c = vo / 2;
  vb = vo + 4 * i_c;
  i_1 = vb / 3 + i_c;
  vs = vb + 1 * i_1;    % la fuente que daría Vo = 1 V
  printf('Vo = %.6g V\n', 4 / vs * vo);
end
