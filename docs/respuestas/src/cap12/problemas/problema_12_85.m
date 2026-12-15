function problema_12_85()
  % Problema 12.85 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): calefactor trifásico de 27 kW.
  % R = Vp^2/P por fase; IL = Vp/R.
  vp = 240 / sqrt(3);
  r = vp^2 / 9e3;
  printf('R por fase = %.6g Ω\n', r);
  printf('IL = %.6g A\n', vp / r);
end
