function problema_6_33()
  % Problema 6.33 (Alexander y Sadiku, 3.ª ed., sección 6.3): equivalente de Thevenin de una red de capacitores.
  % Figura 6.65: VTh por divisor capacitivo; CTh con la fuente en corto: 5 + 3 + 2 F.
  VTh = 15 * 5 / (5 + 3 + 2);
  CTh = 5 + 3 + 2;
  printf('VTh = %.6g V\n', VTh);
  printf('CTh = %.6g F\n', CTh);
end
