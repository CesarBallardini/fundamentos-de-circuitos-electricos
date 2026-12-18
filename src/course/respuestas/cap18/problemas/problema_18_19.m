function problema_18_19()
  % Problema 18.19 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): un ciclo de coseno.
  % Un ciclo de cos 2πt, entre t = 0 y t = 1.
  % Planteo: cos 2πt = (e^(j2πt) + e^(−j2πt))/2; cada exponencial se integra entre 0 y 1.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('F(ω) = %s\n', '$\dfrac{j\omega(1 - e^{-j\omega})}{4\pi^{2} - \omega^{2}}$');
end
