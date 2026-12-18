function problema_13_44()
  % Problema 13.44 (Alexander y Sadiku, 3.ª ed., sección 13.5): un transformador ideal no transmite la cd.
  % cd: el primario es un cortocircuito, i1 = Vo/R y nada se transmite al secundario.
  % ca: v1 = -v2/n, i1 = Vm cos(wt)/(nR), i2 = i1/n.
  printf('i1(t) = %s A\n', '$V_o/R + V_m\cos(\omega t)/(nR)$');
  printf('i2(t) = %s A\n', '$V_m\cos(\omega t)/(n^2R)$');
end
