function problema_6_59()
  % Problema 6.59 (Alexander y Sadiku, 3.ª ed., sección 6.5): divisores inductivos de tensión y de corriente.
  % a) serie: v_k = L_k di/dt con di/dt = vs/(L1 + L2). b) paralelo: i_k = (1/L_k) int v con int v = Leq is.
  % a) v1 = L1 di/dt con di/dt = vs/(L1 + L2); b) i1 = (1/L1) int v con int v = Leq is.
  printf('a) v1 = %s\n', '$v_1=\dfrac{L_1}{L_1+L_2}v_s$');
  printf('a) v2 = %s\n', '$v_2=\dfrac{L_2}{L_1+L_2}v_s$');
  printf('b) i1 = %s\n', '$i_1=\dfrac{L_2}{L_1+L_2}i_s$');
  printf('b) i2 = %s\n', '$i_2=\dfrac{L_1}{L_1+L_2}i_s$');
end
