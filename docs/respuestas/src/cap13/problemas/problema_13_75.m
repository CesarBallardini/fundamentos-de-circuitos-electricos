function problema_13_75()
  % Problema 13.75 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Δ-Y reductor de 4500 a 900 V.
  % n = (900/sqrt(3))/4500; IL = S/(sqrt(3) VL).
  VLp = 4500; VLs = 900; S = 120e3;
  printf('n = %.6g\n', VLs / sqrt(3) / VLp);
  printf('ILp = %.6g A\n', S / (sqrt(3) * VLp));
  printf('ILs = %.6g A\n', S / (sqrt(3) * VLs));
end
