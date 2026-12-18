function problema_6_25()
  % Problema 6.25 (Alexander y Sadiku, 3.ª ed., sección 6.3): divisores capacitivos de tensión y de corriente.
  % a) serie: q = Ceq vs y v1 = q/C1. b) paralelo: i_k = C_k dv/dt con dv/dt = is/(C1 + C2).
  % a) v1 = q/C1 con q = C1 C2/(C1 + C2) vs; b) i1 = C1 dv/dt con dv/dt = is/(C1 + C2).
  printf('a) v1 = %s\n', '$v_1=\dfrac{C_2}{C_1+C_2}v_s$');
  printf('a) v2 = %s\n', '$v_2=\dfrac{C_1}{C_1+C_2}v_s$');
  printf('b) i1 = %s\n', '$i_1=\dfrac{C_1}{C_1+C_2}i_s$');
  printf('b) i2 = %s\n', '$i_2=\dfrac{C_2}{C_1+C_2}i_s$');
end
