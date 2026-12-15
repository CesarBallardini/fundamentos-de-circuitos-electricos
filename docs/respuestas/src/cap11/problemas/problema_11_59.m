function problema_11_59()
  % Problema 11.59 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia reactiva del inductor y del capacitor.
  % Nodal en b; Q = |I|²X del inductor y −|Vb|²/20 del capacitor (eficaces); la mitad con pico.
  ZC = complex(0, -20); Z_rama = 40 + 30i;            % Ω
  Vb = (240 / 50 + 4) / (1 / 50 + 1 / ZC + 1 / Z_rama);   % nodal en b
  QL = abs(Vb / Z_rama)^2 * 30;
  QC = -abs(Vb)^2 / 20;
  printf('Q inductor = %.6g VAR\n', QL);
  printf('Q capacitor = %.6g VAR\n', QC);
  printf('con fasor de pico: Q inductor = %.6g VAR\n', 0.5 * QL);
  printf('con fasor de pico: Q capacitor = %.6g VAR\n', 0.5 * QC);
end
