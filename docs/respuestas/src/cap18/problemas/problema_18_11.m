function problema_18_11()
  % Problema 18.11 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): un ciclo de seno.
  % Pulso senoidal: un ciclo de sen πt entre t = 0 y t = 2, nulo fuera.
  % Planteo: sen πt = (e^(jπt) − e^(−jπt))/2j; se integra cada exponencial entre 0 y 2.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('F(ω) = %s\n', '$\dfrac{\pi(1 - e^{-j2\omega})}{\pi^{2} - \omega^{2}}$');
end
