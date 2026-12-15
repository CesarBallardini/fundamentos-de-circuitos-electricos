function problema_18_9()
  % Problema 18.9 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): pulsos escalonados y rampa negativa.
  % a) 1 para 1 < |t| < 2 y 2 para |t| < 1; b) rampa de 0 a −2 entre 0 y 1.
  % Planteo: a) suma de dos pulsos centrados, 2 sen(ωτ/2)/ω cada uno; b) la rampa del 18.2 por −2.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) Y(ω) = %s\n', '$\dfrac{2(\operatorname{sen}\omega + \operatorname{sen} 2\omega)}{\omega}$');
  printf('b) Z(ω) = %s\n', '$\dfrac{2\left[1 - (1 + j\omega)e^{-j\omega}\right]}{\omega^{2}}$');
end
