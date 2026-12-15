function ejemplo_18_11()
  % Ejemplo 18.11 (Alexander y Sadiku, 3.ª ed., sección 18.7, p. 838): bandas laterales de una señal de AM.
  % Portadora de 1.2 MHz, música de 15 Hz a 30 kHz: cada componente f aparece en fc − f y en fc + f.
  % Respuesta del libro: inferior de 1 170 000 a 1 199 985 Hz; superior de 1 200 015 a 1 230 000 Hz.
  fc = 1.2e6; f_min = 15; f_max = 30e3;   % Hz
  printf('banda lateral inferior = %s Hz\n', sprintf('%.0f a %.0f', fc - f_max, fc - f_min));
  printf('banda lateral superior = %s Hz\n', sprintf('%.0f a %.0f', fc + f_min, fc + f_max));
  printf('ancho de cada banda = %.6g Hz\n', f_max - f_min);
end
