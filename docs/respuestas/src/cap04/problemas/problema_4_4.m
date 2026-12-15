function problema_4_4()
  % Problema 4.4 (Alexander y Sadiku, 3.ª ed., sección 4.2): linealidad suponiendo io = 1 A.
  % Se supone io = 1 A y se recorre la red hacia la fuente; io = 9/Is por linealidad.
  io_supuesta = 1;
  va = 6 * io_supuesta;
  i_2 = io_supuesta + va / 3;   % corriente por el 2 ohm, hacia a
  vb = va + 2 * i_2;
  i_s = i_2 + vb / 4;           % la fuente que daría io = 1 A
  printf('io = %.6g A\n', 9 / i_s * io_supuesta);
end
