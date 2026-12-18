function problema_18_1()
  % Problema 18.1 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): dos pulsos de signo opuesto.
  % Dos pulsos rectangulares de altura 1, uno positivo entre −2 y −1 y otro negativo entre 1 y 2.
  % Planteo: La señal es impar: F = −2j ∫ f(t) sen ωt dt sobre t > 0, con f = −1 entre 1 y 2.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('F(ω) = %s\n', '$\dfrac{2j(\cos\omega - \cos 2\omega)}{\omega}$');
end
