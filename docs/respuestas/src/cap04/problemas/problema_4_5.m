function problema_4_5()
  % Problema 4.5 (Alexander y Sadiku, 3.ª ed., sección 4.2): linealidad suponiendo vo = 1 V.
  % Se supone vo = 1 V y se recorre la escalera hacia la fuente; vo = 15/vs por linealidad.
  vo = 1;                  % valor supuesto
  i_cd = vo / (2 + 4);
  i_bc = vo / 6 + i_cd;
  vb = vo + 3 * i_bc;
  i_ab = vb / 6 + i_bc;
  vs = vb + 2 * i_ab;      % la fuente que daría vo = 1 V
  printf('vo = %.6g V\n', 15 / vs * vo);
end
