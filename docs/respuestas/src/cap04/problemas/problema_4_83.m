function problema_4_83()
  % Problema 4.83 (Alexander y Sadiku, 3.ª ed., sección 4.10): equivalente medido en dos terminales.
  % VTh = voc y RTh = voc/isc.
  voc = 12; isc = 1.5;
  printf('VTh = %.6g V\n', voc);
  printf('RTh = %.6g Ω\n', voc / isc);
end
