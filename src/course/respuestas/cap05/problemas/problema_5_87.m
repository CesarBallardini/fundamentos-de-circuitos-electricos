function problema_5_87()
  % Problema 5.87 (Alexander y Sadiku, 3.ª ed., sección 5.10): no inversor seguido de un amplificador de diferencia.
  % vo1 = (1 + R2/R1) v1; la segunda etapa es un amplificador de diferencia con vp = v2.
  printf('vo = %s\n', '$\left(1+\dfrac{R_4}{R_3}\right)v_2-\dfrac{R_4}{R_3}\left(1+\dfrac{R_2}{R_1}\right)v_1$');
  printf('como restador = %s\n', '$\dfrac{R_4}{R_3}=\dfrac{R_1}{R_2}$, que da $v_o=\left(1+\dfrac{R_1}{R_2}\right)(v_2-v_1)$');
end
