import * as DialogPrimitive from '@radix-ui/react-dialog';
import { X } from 'lucide-react';
import { cn } from '../../lib/utils.js';

export const Dialog = DialogPrimitive.Root;
export const DialogPortal = DialogPrimitive.Portal;
export const DialogOverlay = ({ className, ...props }) => <DialogPrimitive.Overlay className={cn('fixed inset-0 z-50 bg-black/70 backdrop-blur-sm data-[state=open]:animate-in data-[state=closed]:animate-out', className)} {...props} />;
export const DialogContent = ({ className, children, hideClose = false, ...props }) => <DialogPortal container={document.getElementById('ov')}><DialogOverlay /><DialogPrimitive.Content className={cn('fixed left-1/2 top-1/2 z-[51] max-h-[88vh] w-[min(780px,94vw)] -translate-x-1/2 -translate-y-1/2 overflow-hidden rounded-2xl border border-amber-200/15 bg-[#171a17]/95 text-stone-100 shadow-2xl shadow-black/60 outline-none backdrop-blur-2xl', className)} {...props}>{children}{!hideClose&&<DialogPrimitive.Close className="absolute right-4 top-4 rounded p-1 text-stone-400 hover:bg-white/10 hover:text-white focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-300" aria-label="Close"><X size={18}/></DialogPrimitive.Close>}</DialogPrimitive.Content></DialogPortal>;
export const DialogTitle = DialogPrimitive.Title;
export const DialogDescription = DialogPrimitive.Description;
