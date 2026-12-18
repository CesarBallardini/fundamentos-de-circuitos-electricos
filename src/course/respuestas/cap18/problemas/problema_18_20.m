function problema_18_20()
  % Problema 18.20 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): transformada de una señal periódica.
  % a) Transformada de una señal periódica dada por su serie exponencial; b) onda cuadrada de período 2π.
  % Planteo: a) cada término cn e^(jnω0t) se transforma en 2πcn δ(ω − nω0), como 1 ⇔ 2πδ(ω); b) ω0 = 1 rad/s, c0 = ½
  % y cn = 1/(jπn) para n impar (0 para n par).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F(ω) = %s\n', '$2\pi\sum_{n=-\infty}^{\infty} c_n\,\delta(\omega - n\omega_0)$');
  printf('b) F(ω) = %s\n', '$\pi\delta(\omega) - 2j\sum_{n\ \mathrm{impar}}\dfrac{\delta(\omega - n)}{n}$');
end
