function propio_7_6()
  % Ejemplo propio 7.6: el tiempo de actuación de una bobina de disparo.
  % Bobina de 22 Ω y 0.11 H conectada a la batería en t = 0; el mecanismo se libera con 3 A.
  % Resultados de los apuntes: τ = 5 ms, 4.58 ms, 6.93 ms y 9.73 ms; tensión mínima 66 V; i(τ) = 3.161 A con 110 V.
  R = 22; L = 0.11; umbral = 3;
  tau = L / R;
  printf('τ = %.6g ms\n', tau * 1e3);
  printf('i(∞) = %.6g A\n', 110 / R);
  for V = [110 88 77]
    i_inf = V / R;
    printf('td con %g V = %.6g ms\n', V, tau * log(i_inf / (i_inf - umbral)) * 1e3);
  end
  printf('V mínima = %.6g V\n', umbral * R);
  printf('i(τ) con 110 V = %.6g A\n', 110 / R * (1 - exp(-1)));
end
