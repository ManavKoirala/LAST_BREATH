import * as React from 'react';
import { cva } from 'class-variance-authority';
import { cn } from '../../lib/utils.js';

const buttonVariants = cva('inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-semibold transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-300 disabled:pointer-events-none disabled:opacity-40', {
  variants: { variant: { default: 'bg-amber-300 text-stone-950 hover:bg-amber-200', secondary: 'border border-white/15 bg-white/5 text-stone-100 hover:bg-white/10', ghost: 'text-stone-200 hover:bg-white/10', destructive: 'bg-red-900/80 text-white hover:bg-red-800' }, size: { default: 'h-10 px-4 py-2', sm: 'h-8 rounded px-3 text-xs', icon: 'h-9 w-9' } }, defaultVariants: { variant: 'secondary', size: 'default' },
});
export const Button = React.forwardRef(({ className, variant, size, type = 'button', ...props }, ref) => <button ref={ref} type={type} className={cn(buttonVariants({ variant, size, className }))} {...props} />);
Button.displayName = 'Button';
